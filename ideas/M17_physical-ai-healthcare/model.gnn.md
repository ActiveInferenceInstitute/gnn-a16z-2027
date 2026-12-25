# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

A compact categorical Active Inference model of the physical-AI thesis in "The physical AI revolution". The decision maker is a hospital operations leader or task router deciding whether to keep a hands-on care task human-only, deploy partial physical AI, or scale physical AI across tasks. Hidden state s tracks the automation state of hands-on clinical and behind-the-scenes tasks: s[0] human-only bottleneck where scarce, expensive staff cap the number of patients seen, s[1] partial physical-AI assistance where general-purpose robot models and cheaper hardware automate part of a task and return physician hours, and s[2] scaled physical-AI task coverage that expands care supply. Observations o are noisy readouts of automation value: o[0] staffing constraint, o[1] partial automation value, and o[2] expanded care supply. Actions u are u[0] keep human-only, u[1] deploy partial physical AI, and u[2] scale across tasks. Because automation readiness is not directly observed and varies across tasks, the router must infer it from staffing and capacity signals; C prefers o[2] > o[1] > o[0], D starts mostly in the human-only bottleneck, and B makes partial deployment the route from s[0] to s[1] and task-wide scaling the route from s[1] to s[2], with premature scaling from s[0] delivering little value. The intended adaptive policy is to deploy partial physical AI first, scale once partial automation proves reliable, and avoid leaving tasks human-only when staffing is the binding constraint. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply; cols s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=keep human-only, u[1]=deploy partial AI, u[2]=scale across tasks
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=human-only bottleneck, s[1]=partial physical-AI assistance, s[2]=scaled task coverage
E[3,type=float]         # Habit prior over u[0]=keep human-only, u[1]=deploy partial AI, u[2]=scale
s[3,1,type=float]       # Current hidden-state belief: s[0]=human-only bottleneck, s[1]=partial AI assistance, s[2]=scaled task coverage
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply
u[1,type=int]           # Chosen action index: u[0]=keep human-only, u[1]=deploy partial physical AI, u[2]=scale across tasks
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: noisy readout of hands-on task automation state; columns are P(o | s) and sum to 1.
# Columns: s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage. Rows: o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply.
A={
  (0.86, 0.14, 0.04),
  (0.11, 0.72, 0.15),
  (0.03, 0.14, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Action u[0] = keep human-only: holds the staffing bottleneck and lets automation readiness decay.
# Action u[1] = deploy partial physical AI: moves s[0] to s[1] and returns physician hours.
# Action u[2] = scale across tasks: moves s[1] strongly to s[2], but premature scaling from s[0] has low reliability.
B={
  ( (0.86, 0.45, 0.18),
    (0.10, 0.45, 0.45),
    (0.04, 0.10, 0.37) ),
  ( (0.22, 0.11, 0.07),
    (0.63, 0.55, 0.38),
    (0.15, 0.34, 0.55) ),
  ( (0.58, 0.13, 0.06),
    (0.30, 0.22, 0.34),
    (0.12, 0.65, 0.60) )
}

# C: log preferences that favor expanded care supply: o[0] < o[1] < o[2].
C={(-1.5, 0.6, 1.4)}

# D: starts mostly in the human-only bottleneck state.
D={(0.60, 0.28, 0.12)}

# E: habit leans toward human-only staffing, the status quo.
E={(0.46, 0.32, 0.22)}

## Equations

# Generative model for the hospital physical-AI task router:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=human-only, s[1]=partial AI, s[2]=scaled coverage to o[0..2];
# B[u, s', s] = P(s' | s, u) encodes how u[0]=human-only, u[1]=partial AI, u[2]=scale across tasks shift automation.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 convention);
# policy posterior q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# The pragmatic term rewards returning physician hours and expanding care supply; the epistemic term rewards
# partial deployments that reveal whether physical AI is reliable enough to scale across tasks.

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

Hospital Physical-AI Task Router v2 - v2 Active Inference refinement of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
