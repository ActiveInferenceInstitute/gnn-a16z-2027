# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

This is a compact categorical Active Inference model of the physical-AI thesis in "The physical AI revolution": the decision maker is a hospital operations leader or task router deciding whether to keep a hands-on care task human-only, deploy partial physical AI, or scale physical AI across tasks. The hidden state s is the task's automation readiness: s[0] a human-only bottleneck where scarce, expensive staff cap how many patients the system can see, s[1] partial physical-AI assistance where general-purpose robot models and cheaper hardware automate part of the task and return physician hours, and s[2] scaled physical-AI task coverage that expands the supply of care. Observations o are noisy value readouts: o[0] a staffing constraint, o[1] partial automation value, and o[2] expanded care supply; actions u are u[0] keep the task human-only, u[1] deploy partial physical AI, and u[2] scale physical AI across tasks. C prefers expanded care supply over partial automation value over staffing constraints, and D starts mostly at the human-only bottleneck. B is state-contingent: partial deployment moves s[0] to s[1] and sustains s[2] with a human in the loop, scaling converts s[1] strongly to s[2] but delivers little from human-only and degrades coverage when it outruns oversight, and keeping tasks human-only is a deliberately dominated status-quo foil. Because readiness is never directly observed, the leader must infer it from staffing pressure and automation results and change routing as the belief shifts. The intended adaptive policy deploys partial physical AI while human-only, scales once partial automation value is evident, then returns to partial deployment to sustain coverage; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply; columns s[0]=human-only, s[1]=partial AI assistance, s[2]=scaled coverage
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=keep human-only (dominated foil), u[1]=deploy partial physical AI, u[2]=scale across tasks
C[3,type=float]         # Log-preference over o: o[2]=expanded care supply best, o[1]=partial automation value next, o[0]=staffing constraint worst
D[3,1,type=float]       # Prior over s[0]=human-only bottleneck, s[1]=partial physical AI, s[2]=scaled coverage
E[3,type=float]         # Habit prior over u[0]=human-only, u[1]=partial AI, u[2]=scale
s[3,1,type=float]       # Current hidden-state belief: s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
o[3,1,type=int]         # Observation: o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply
u[1,type=int]           # Chosen action index: u[0]=human-only, u[1]=partial AI, u[2]=scale
π[3,type=float]         # Policy posterior over u[0]=human-only, u[1]=partial AI, u[2]=scale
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

# A: noisy automation-value readout P(o | s); rows are o[0]=staffing constraint, o[1]=partial automation value,
# o[2]=expanded care supply; columns are s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage; columns sum to 1.
A={
  (0.86, 0.16, 0.04),
  (0.11, 0.68, 0.16),
  (0.03, 0.16, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=keep human-only (deliberately dominated status-quo foil): holds s0 (next s0=0.88),
# collapses partial s1 toward s0/s1 (0.58/0.36), and collapses scaled s2 toward s0/s1 (0.66/0.28).
# Slice u[1]=deploy partial physical AI: moves s0 to s1 (next s1=0.74), sustains s1 (0.70), and sustains
# scaled coverage s2 with a human in the loop (next s2=0.71, s1=0.26).
# Slice u[2]=scale across tasks: weak from s0 (next s0=0.46, s1=0.40, s2=0.14); converts s1 strongly to
# s2 (0.82); degrades coverage when scaling outruns oversight (next s2=0.16, s1=0.54, s0=0.30).
B={
  ( (0.88, 0.58, 0.66),
    (0.10, 0.36, 0.28),
    (0.02, 0.06, 0.06) ),
  ( (0.20, 0.06, 0.03),
    (0.74, 0.70, 0.26),
    (0.06, 0.24, 0.71) ),
  ( (0.46, 0.04, 0.30),
    (0.40, 0.14, 0.54),
    (0.14, 0.82, 0.16) )
}

# C: log-preferences over o; expanded care supply ranks highest, partial automation value next, staffing constraint lowest.
C={(-1.55, 0.45, 1.65)}

# D: prior over automation readiness; the human-only bottleneck dominates as the current starting point.
D={(0.58, 0.29, 0.13)}

# E: habit prior leans toward human-only staffing, the status quo for hands-on care.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model for the hospital physical-AI task router:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage to
# o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply.
# B[u, s', s] = P(s' | s, u) for u[0]=human-only, u[1]=partial physical AI, u[2]=scale across tasks.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -1.55 q(o0 | u) + 0.45 q(o1 | u) + 1.65 q(o2 | u), with C = (-1.55, 0.45, 1.65).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.42, 0.34, 0.24) and gamma = 16.
# Pragmatic work: partial deployment u1 is best at pure s0 (EU 0.071, policy 0.953) and sustains s2
# (EU 0.991 at pure s2); scaling u2 is best at pure s1 (EU 1.086). At D, u1 (policy 0.484) and u2
# (0.516) are close and the opening observation resolves the route. Keeping human-only u0 is a
# deliberately dominated foil (EFE-optimal 0/231) and is never selected.
# Epistemic work: scaling across tasks u2 is IG-maximal over most of the belief simplex (217/231 grid
# points; mean IG 0.404 vs 0.289 for u1 and 0.276 for u0), because its outcome spreads across all three
# automation states; partial deployment u1 is never IG-maximal (0/231) and is selected pragmatically.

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

Hospital Physical-AI Task Router v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
