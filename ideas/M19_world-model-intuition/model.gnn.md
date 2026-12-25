# GNN Model: Inverse-Question World Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Inverse-Question World Model

## ModelAnnotation

A compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer". The decision maker is a scientific research lead choosing among running a conventional forward simulation (u0), asking the AI world model an inverse question such as "What would make this happen?" (u1), or running a fast physical check on the proposed answer (u2). Hidden state s[0..2] tracks how far an answer has been grounded: an unverified guess (s0), a checkable candidate (s1), or a verified insight (s2), while noisy observations o[0..2] read out an ungrounded answer (o0), a testable lead (o1), or a verified answer (o2). The preference vector C=(-2.2, 0.4, 2.4) ranks verified answers above testable leads above ungrounded answers, and D=(0.62, 0.24, 0.14) starts mostly on unverified guesses because the world model's intuition must still be grounded. Because grounding status is only read through noisy outputs, the agent must infer s from observations and weigh inverse questioning's broad, information-rich candidate generation against fast checking's pragmatically decisive conversion and forward simulation's preservation of verified insight. The design is meant to ask inverse questions when the belief is ungrounded, run fast physical checks once a candidate is testable, and preserve verified insight with forward simulation; the seed-0 rollout exercises all three tools (u0=6, u1=4, u2=2). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI world-model capability.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=ungrounded, o1=testable lead, o2=verified answer
D[3,1,type=float]       # Prior over initial hidden states: s0=unverified guess, s1=checkable candidate, s2=verified insight
E[3,type=float]         # Habit prior over actions: u0=forward simulation, u1=inverse question, u2=fast physical check
s[3,1,type=float]       # Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight
o[3,1,type=int]         # Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer
u[1,type=int]           # Chosen action index: u[0]=run forward simulation, u[1]=ask inverse question, u[2]=run fast physical check
π[3,type=float]         # Policy over the three actions (u0, u1, u2)
G[π,type=float]         # Expected free energy per policy
t[1,type=int]           # Discrete time step

## Connections

D>s
s-A
A-o
s>s_prime
s-B
C>G
E>π
G>π
π>u
B>u
u>s_prime

## InitialParameterization

# A: noisy readout of grounding status. Rows are observations o0/o1/o2 and columns
# are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with 0.78, s1 emits
# o1 with 0.66, and s2 emits o2 with 0.70, with asymmetric off-diagonal confusion
# (for example, s2 reads out as o0 with 0.14; s1 reads out as o2 with 0.12).
A={
  (0.78, 0.22, 0.14),
  (0.14, 0.66, 0.16),
  (0.08, 0.12, 0.70)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (forward simulation) preserves the current grounding state: column s0 stays
#    s0 (0.80), column s1 stays s1 (0.64), and column s2 stays s2 (0.76) with mild leak.
# u1 (inverse question) produces answers across all three grounding statuses from
#    every previous state (columns s0=(0.30,0.36,0.34), s1=(0.24,0.40,0.36),
#    s2=(0.18,0.38,0.44)); it is deliberately the broad, information-rich probe, and
#    speculation can disturb a verified insight.
# u2 (fast physical check) cannot ground an unverified guess (column s0 stays s0 at
#    0.70), converts a checkable candidate into a verified insight (column s1 has
#    s2=0.71), and reconfirms a verified insight less strongly than u0 (column s2 has
#    s2=0.66 with 0.22 leak to s1).
B={
  ( (0.80, 0.22, 0.10),
    (0.14, 0.64, 0.14),
    (0.06, 0.14, 0.76) ),
  ( (0.30, 0.24, 0.18),
    (0.36, 0.40, 0.38),
    (0.34, 0.36, 0.44) ),
  ( (0.70, 0.12, 0.12),
    (0.22, 0.17, 0.22),
    (0.08, 0.71, 0.66) )
}

# C: log-preferences over observations o0 < o1 < o2 (ungrounded < testable lead < verified answer).
C={(-2.2, 0.4, 2.4)}

# D: prior over initial hidden states s0/s1/s2; starts mostly on an unverified guess,
# with checkable candidates and a small share of verified insights.
D={(0.62, 0.24, 0.14)}

# E: habit prior over actions; mildly favors conventional forward simulation over
# inverse questioning and physical checks.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) + 0.4 q(o1 | u) + 2.4 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.42, 0.34, 0.24); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.62, 0.24, 0.14):
#   u0: EU = -0.554, IG = 0.271, neg-EFE = -0.283, q(pi = u0) = 0.000
#   u1: EU = +0.146, IG = 0.303, neg-EFE = +0.449, q(pi = u1) = 0.999
#   u2: EU = -0.241, IG = 0.305, neg-EFE = +0.064, q(pi = u2) = 0.001
# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u2 (p = 1.000); s2 -> u0 (p = 0.924).
# Epistemic reading: u1 has the highest mean IG over the 21x21 simplex grid
# (0.298 vs 0.274 for u0 and 0.278 for u2), is IG-maximal at every pure state, and
# wins IG on 126/231 grid beliefs; at the prior D, u2 is essentially tied on IG
# (0.305 vs 0.303), so u1's first-step choice is driven mainly by its pragmatic edge.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ActInfOntologyAnnotation

A=LikelihoodMatrix
B=TransitionMatrix
C=LogPreferenceVector
D=PriorOverHiddenStates
E=Habit
G=ExpectedFreeEnergy
s=HiddenState
s_prime=NextHiddenState
o=Observation
π=PolicyVector
u=Action
t=Time

## ModelParameters

# B stores action slices with rows = next states and columns = previous states.
b_tensor_order: action_next_state_previous_state

num_hidden_states: 3
num_obs: 3
num_actions: 3
num_timesteps: 12
gamma: 16.0

## Footer

Inverse-Question World Model v3 - GNN representation of a16z Big Ideas 2027 idea M19 (Scott Duke Kominers: "AI will start to see straight to the answer").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
