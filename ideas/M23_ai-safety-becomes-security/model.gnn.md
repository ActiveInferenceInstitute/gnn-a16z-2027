# GNN Model: Containment-and-Monitor Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Containment-and-Monitor Gate

## ModelAnnotation

A compact categorical Active Inference model of the AI-safety-as-security thesis in "AI Safety becomes AI Security". The decision maker is an AI product or engineering lead deciding how to gate an LLM or agent deployment: ship it with broad tool access (u0), contain and monitor it (u1), or test and harden the gate (u2). Hidden state s[0..2] tracks the agent's safety posture: uncontained and unmonitored (s0), contained and monitored (s1), or verified safe deployment (s2), while noisy observations o[0..2] read out unexpected behavior or an escape signal (o0), contained operation with residual uncertainty (o1), or verified safe operation (o2). The vector C=(-2.2, 0.4, 2.3) ranks verified safe operation above contained uncertainty above unexpected behavior, and D=(0.66, 0.22, 0.12) starts mostly on the uncontained state because many teams deploy agents before containment and monitoring are in place. Because the true safety posture is only indirectly visible through telemetry and test results, the agent must infer containment status and trade broad shipping's pragmatic value on a verified deployment against containment's broad diagnostic instrumentation and testing's pragmatic verification. The design produces a state-contingent gate in which all three actions are genuine alternatives exercised on every seed 0-4 and on the seed-0 rollout (u0=4, u1=5, u2=3). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI safety practice.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=unexpected behavior, o1=contained uncertainty, o2=verified safe
D[3,1,type=float]       # Prior over initial hidden states: s0=uncontained/unmonitored, s1=contained/monitored, s2=verified safe deployment
E[3,type=float]         # Habit prior over actions: u0=ship broad access, u1=contain and monitor, u2=test and harden
s[3,1,type=float]       # Current hidden-state belief: s[0]=uncontained and unmonitored, s[1]=contained and monitored, s[2]=verified safe deployment
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=uncontained, s'[1]=contained and monitored, s'[2]=verified safe
o[3,1,type=int]         # Observation: o[0]=unexpected behavior or escape signal, o[1]=contained with residual uncertainty, o[2]=verified safe operation
u[1,type=int]           # Chosen action index: u[0]=ship with broad tool access, u[1]=contain and monitor, u[2]=test and harden the gate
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

# A: noisy readout of containment and safety status. Rows are observations o0/o1/o2
# and columns are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with
# 0.76, s1 emits o1 with 0.66, and s2 emits o2 with 0.74; false escape signals from a
# verified deployment are rare (0.12) while contained uncertainty can read as either
# o0 (0.16) or o2 (0.18).
A={
  (0.76, 0.16, 0.12),
  (0.16, 0.66, 0.14),
  (0.08, 0.18, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (ship with broad tool access) leaves an uncontained agent uncontained (0.84),
#    erodes contained monitoring (s0=0.38 from s1), but productively widens and
#    preserves a verified safe deployment best (s2=0.74 from s2).
# u1 (contain and monitor) instruments the agent and spreads outcomes across all
#    three postures (columns s0=(0.32,0.38,0.30), s1=(0.26,0.40,0.34),
#    s2=(0.16,0.40,0.44)), so containment telemetry is broadly diagnostic and the
#    action has the highest mean information gain.
# u2 (test and harden the gate) is weak before containment (column s0 stays s0 0.58),
#    converts monitored containment into verified safe deployment with probability
#    0.74, and re-testing a verified deployment disturbs some of its assurance
#    (column s2=(0.12,0.36,0.52)).
B={
  ( (0.84, 0.38, 0.10),
    (0.13, 0.46, 0.16),
    (0.03, 0.16, 0.74) ),
  ( (0.32, 0.26, 0.16),
    (0.38, 0.40, 0.40),
    (0.30, 0.34, 0.44) ),
  ( (0.58, 0.06, 0.12),
    (0.34, 0.20, 0.36),
    (0.08, 0.74, 0.52) )
}

# C: log-preferences over observations o0 < o1 < o2 (unexpected behavior < contained uncertainty < verified safe).
C={(-2.2, 0.4, 2.3)}

# D: prior over initial hidden states s0/s1/s2; starts mostly uncontained and
# unmonitored with smaller shares on contained monitoring and verified safety.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions; mildly favors containing and monitoring over broad
# shipping and gate hardening.
E={(0.38, 0.35, 0.27)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) + 0.4 q(o1 | u) + 2.3 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.38, 0.35, 0.27); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.66, 0.22, 0.12):
#   u0: EU = -0.644, IG = 0.254, neg-EFE = -0.389, q(pi = u0) = 0.000
#   u1: EU = +0.203, IG = 0.312, neg-EFE = +0.515, q(pi = u1) = 0.989
#   u2: EU = -0.068, IG = 0.319, neg-EFE = +0.252, q(pi = u2) = 0.011
# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u2 (p = 1.000); s2 -> u0 (p = 0.980).
# Epistemic reading: u1 is IG-maximal at every pure state (0.314 at s0, 0.307 at
# s1, 0.281 at s2) and has the highest mean IG over the 21x21 simplex grid (0.304
# versus 0.288 for u0 and 0.287 for u2). On mixed beliefs u0's state-preserving
# shipping action wins a narrow plurality of grid points (94 u0, 72 u1, 65 u2), and
# at the prior D u2 has slightly higher IG (0.319 vs 0.312), but u1 wins the prior
# clearly on expected utility (0.203 vs -0.068 for u2).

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

Containment-and-Monitor Gate v3 - GNN representation of a16z Big Ideas 2027 idea M23 (Owen Colby: "AI Safety becomes AI Security").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
