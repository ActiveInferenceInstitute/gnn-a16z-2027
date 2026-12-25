# GNN Model: Inverse-Question World Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Inverse-Question World Model

## ModelAnnotation

A compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer". The decision maker is a scientific research lead choosing among running a conventional forward simulation (u0), asking the AI world model an inverse question such as "What would make this happen?" (u1), or running a fast physical check on the proposed answer (u2). Hidden state s[0..2] tracks how far an answer has been grounded: an unverified guess (s0), a checkable candidate (s1), or a verified insight (s2), while noisy observations o[0..2] read out an ungrounded answer (o0), a testable lead (o1), or a verified answer (o2). The log-preference vector C ranks verified answers above testable leads above ungrounded answers, and the prior D starts mostly on unverified guesses because the world model's intuition must still be grounded. Because grounding status is only indirectly observed through noisy readouts, the agent must infer s from observations and weigh the epistemic value of a diagnostic check against the pragmatic value of moving toward verified insight. In the intended adaptive policy, the agent asks inverse questions when it believes the answer is unverified, runs fast physical checks once a checkable candidate exists, and uses forward simulation to preserve and extend verified knowledge. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI world-model capability.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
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

# A: noisy readout of grounding status; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.76, 0.16, 0.04),
  (0.19, 0.68, 0.18),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = run forward simulation, action 1 = ask inverse question, action 2 = run fast physical check.
# u0 (forward simulation) is slow from s0 but strongly preserves a verified insight s2.
# u1 (inverse question) moves an unverified guess s0 to a checkable candidate s1,
#    but speculation can disturb a verified insight.
# u2 (fast physical check) converts a checkable candidate s1 into a verified insight s2,
#    but cannot ground an unverified guess on its own.
B={
  ( (0.80, 0.30, 0.04),
    (0.18, 0.52, 0.16),
    (0.02, 0.18, 0.80) ),
  ( (0.08, 0.10, 0.15),
    (0.74, 0.55, 0.45),
    (0.18, 0.35, 0.40) ),
  ( (0.65, 0.05, 0.05),
    (0.25, 0.15, 0.25),
    (0.10, 0.80, 0.70) )
}

# C: log-preferences over observations o0 < o1 < o2 (ungrounded < testable < verified).
C={(-2.0, 0.5, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly on an unverified guess.
D={(0.55, 0.30, 0.15)}

# E: habit prior over actions; mildly favors conventional forward simulation.
E={(0.45, 0.30, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),
#   with q(s_0) initialized from D.
# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].
# Epistemic value (expected state information gain): IG(u) = I(S'; O)
#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).
# Here the pragmatic term rewards moving toward verified answers (o2), while the epistemic
# term rewards actions whose predicted state makes the next observation diagnostic of grounding.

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

Inverse-Question World Model v2 - GNN representation of a16z Big Ideas 2027 idea M19 (Scott Duke Kominers: "AI will start to see straight to the answer").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
