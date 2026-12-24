# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

A compact categorical Active Inference model of the physical-AI thesis in "The physical AI revolution". The decision maker is a hospital operations leader or task router deciding whether to keep a hands-on care task human-only, deploy partial physical AI, or scale physical AI across tasks. Hidden state s tracks the automation state of hands-on tasks: human-only bottleneck (s0), partial physical-AI assistance (s1), or scaled physical-AI task coverage (s2). Observations o are noisy readouts of automation value: staffing constraint (o0), partial automation value (o1), and expanded care supply (o2). Actions u are keep human-only (u0), deploy partial physical AI (u1), and scale across tasks (u2). The preference vector C favors expanded care supply with o2 preferred to o1 preferred to o0, and D starts mostly in the human-only bottleneck state. The model is an illustrative decision architecture, not an empirical forecast of hospital robotics adoption.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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
A={
  (0.84, 0.15, 0.04),
  (0.12, 0.71, 0.17),
  (0.04, 0.14, 0.79)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = keep human-only, action 1 = deploy partial physical AI, action 2 = scale across tasks.
B={
  ( (0.88, 0.25, 0.06),
    (0.09, 0.65, 0.24),
    (0.03, 0.10, 0.70) ),
  ( (0.38, 0.07, 0.03),
    (0.54, 0.47, 0.12),
    (0.08, 0.46, 0.85) ),
  ( (0.42, 0.05, 0.02),
    (0.42, 0.35, 0.08),
    (0.16, 0.60, 0.90) )
}

# C: log preferences that favor expanded care supply: o0 < o1 < o2.
C={(-1.5, 0.6, 1.4)}

# D: starts mostly in the human-only bottleneck state.
D={(0.68, 0.22, 0.10)}

# E: habit leans toward human-only staffing, the status quo.
E={(0.50, 0.30, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# Here B encodes how keeping tasks human-only, deploying partial physical AI, or scaling
# across tasks moves a hospital from staffing bottlenecks to expanded care supply.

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

Hospital Physical-AI Task Router v1 - GNN representation of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
