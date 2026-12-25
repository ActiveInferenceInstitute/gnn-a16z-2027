# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

A compact categorical Active Inference model of the physical-AI thesis in "The physical AI revolution". The decision maker is a hospital operations leader routing a hands-on care task, and the hidden state s is the task's automation readiness: s[0] human-only, where scarce and expensive staff cap how many patients the system can see, s[1] partial physical-AI assistance, where general-purpose robot models and cheaper hardware automate part of the task and return physician hours, and s[2] scaled physical-AI task coverage that expands the supply of care. Observations o are noisy value readouts: o[0] a staffing constraint, o[1] partial automation value, and o[2] expanded care supply. Actions u are u[0] keep the task human-only, u[1] deploy partial physical AI, and u[2] scale physical AI across tasks. C prefers expanded care supply (o[2] > o[1] > o[0]), D starts mostly at the human-only bottleneck, and B is state-contingent: keeping tasks human-only holds s[0] and lets readiness decay elsewhere, partial deployment moves s[0] to s[1] and is what sustains s[2] with a human in the loop, and scaling moves s[1] strongly to s[2] but delivers little value from a human-only start and degrades coverage when it outruns oversight. Because readiness is never directly observed, the leader must infer it from staffing pressure and automation results and change routing as the belief shifts. The intended adaptive policy deploys partial physical AI while the task is human-only, scales once partial automation value is evident, then returns to partial deployment to sustain coverage and reliability, while human-only routing remains a dominated fallback. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply; columns s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=human-only, u[1]=partial AI, u[2]=scale across tasks
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
E[3,type=float]         # Habit prior over u[0]=human-only, u[1]=partial AI, u[2]=scale
s[3,1,type=float]       # Current hidden-state belief: s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply
u[1,type=int]           # Chosen action index: u[0]=human-only, u[1]=partial AI, u[2]=scale
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: noisy automation-value readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.85, 0.12, 0.03),
  (0.11, 0.78, 0.11),
  (0.04, 0.10, 0.86)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=keep human-only: holds s[0] but collapses partial and scaled coverage over time.
# Slice u[1]=deploy partial physical AI: moves s[0] to s[1] and sustains s[2] with a human in the loop.
# Slice u[2]=scale across tasks: moves s[1] strongly to s[2] but delivers little from a human-only
# start and degrades coverage when scaling outruns oversight.
B={
  ( (0.78, 0.45, 0.30),
    (0.17, 0.45, 0.55),
    (0.05, 0.10, 0.15) ),
  ( (0.25, 0.10, 0.05),
    (0.65, 0.65, 0.30),
    (0.10, 0.25, 0.65) ),
  ( (0.55, 0.08, 0.10),
    (0.35, 0.22, 0.50),
    (0.10, 0.70, 0.40) )
}

# C: log-preferences; expanded care supply ranks o[2] > o[1] partial automation value > o[0] staffing constraint.
C={(-1.5, 0.6, 1.4)}

# D: prior over automation readiness; the human-only bottleneck dominates as the current starting point.
D={(0.60, 0.28, 0.12)}

# E: habit prior leans toward human-only staffing, the status quo for hands-on care.
E={(0.44, 0.33, 0.23)}

## Equations

# Generative model for the hospital physical-AI task router:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage to
# o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply.
# B[u, s', s] = P(s' | s, u) for u[0]=human-only, u[1]=partial physical AI, u[2]=scale across tasks.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: partial deployment and scaling are preferred when they are likely to return physician
# hours (o[1]) or expand care supply (o[2]) rather than reproduce the staffing constraint (o[0]).
# Epistemic work: a partial deployment is preferred when its reliability readout most clearly reveals
# whether the task is ready to scale, so scaling is not attempted on an unverified base.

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

## Footer

Hospital Physical-AI Task Router v2 - Active Inference refinement of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
