# GNN Model: Containment-and-Monitor Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Containment-and-Monitor Gate

## ModelAnnotation

A compact categorical Active Inference model of the AI-safety-as-security thesis in "AI Safety becomes AI Security". The decision maker is an AI product or engineering lead deciding how to gate an LLM or agent deployment: ship it with broad tool access (u0), contain and monitor it (u1), or test and harden the gate (u2). Hidden state s[0..2] tracks the agent's safety posture: uncontained and unmonitored (s0), contained and monitored (s1), or verified safe deployment (s2), while noisy observations o[0..2] read out unexpected behavior or an escape signal (o0), contained operation with residual uncertainty (o1), or verified safe operation (o2). The log-preference vector C ranks verified safe operation above contained uncertainty above unexpected behavior, and the prior D starts mostly on the uncontained state because many teams deploy agents before containment and monitoring are in place. Because an agent's true safety posture is only indirectly visible through telemetry and test results, the agent must infer containment status and trade the speed of broad access against the epistemic and pragmatic value of containment and hardening. The intended adaptive policy contains and monitors an uncontained agent, tests and hardens once it is contained, and widens tool access only after safety is verified, returning to containment or re-testing when telemetry suggests containment slipped. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI safety practice.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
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

# A: noisy readout of agent containment and safety status; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.76, 0.14, 0.04),
  (0.19, 0.66, 0.18),
  (0.05, 0.20, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ship with broad tool access, action 1 = contain and monitor, action 2 = test and harden the gate.
# u0 (broad tool access) leaves an uncontained agent uncontained and erodes contained deployments,
#    but once safety is verified it productively widens the verified deployment while occasionally reopening gaps.
# u1 (contain and monitor) moves an uncontained agent into monitored containment and preserves verified safety.
# u2 (test and harden) converts monitored containment into verified safe deployment,
#    and competes with u1 for maintaining an already-verified deployment.
B={
  ( (0.75, 0.40, 0.03),
    (0.15, 0.45, 0.15),
    (0.10, 0.15, 0.82) ),
  ( (0.10, 0.05, 0.04),
    (0.72, 0.55, 0.18),
    (0.18, 0.40, 0.78) ),
  ( (0.45, 0.04, 0.03),
    (0.45, 0.14, 0.22),
    (0.10, 0.82, 0.75) )
}

# C: log-preferences over observations o0 < o1 < o2 (unexpected behavior < contained uncertainty < verified safe).
C={(-2.0, 0.5, 2.0)}

# D: prior over initial hidden states s0/s1/s2; starts mostly uncontained and unmonitored.
D={(0.55, 0.30, 0.15)}

# E: habit prior over actions; leans slightly toward shipping with broad tool access.
E={(0.40, 0.35, 0.25)}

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
# The pragmatic term rewards verified safe operation (o2); the epistemic term rewards containment
# and testing that make the agent's safety posture observable and resolve residual uncertainty.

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

Containment-and-Monitor Gate v2 - GNN representation of a16z Big Ideas 2027 idea M23 (Owen Colby: "AI Safety becomes AI Security").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
