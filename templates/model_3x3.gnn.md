# GNN Model: <ModelName from corpus/ideas.yaml>

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

<Exact ModelName from corpus/ideas.yaml>

## ModelAnnotation

<State in 1-3 plain sentences: the decision maker, the three hidden states s0/s1/s2,
the three observation classes o0/o1/o2, the three actions u0/u1/u2, what the
preference vector C favors, and why the model is a coarse illustrative decision
architecture rather than an empirical forecast. Keep the cardinalities at 3.>

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation
u[1,type=int]           # Chosen action index
π[3,type=float]         # Policy over the three actions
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

# A: P(o | s); rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.80, 0.15, 0.05),
  (0.15, 0.70, 0.20),
  (0.05, 0.15, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = <label>, action 1 = <label>, action 2 = <label>.
B={
  ( (0.80, 0.10, 0.05),
    (0.20, 0.75, 0.15),
    (0.00, 0.15, 0.80) ),
  ( (0.50, 0.05, 0.00),
    (0.45, 0.55, 0.10),
    (0.05, 0.40, 0.90) ),
  ( (0.35, 0.00, 0.00),
    (0.40, 0.45, 0.05),
    (0.25, 0.55, 0.95) )
}

# C: log-preferences; order the observations from least to most preferred.
C={(-2.0, 0.0, 2.0)}

# D: prior over the three hidden states; must sum to 1.
D={(0.70, 0.20, 0.10)}

# E: habit prior over the three actions; must sum to 1.
E={(0.34, 0.33, 0.33)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).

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

<ModelName> v1 - GNN representation of a16z Big Ideas 2027 idea <Mxx> (<Contributors>: "<Title>").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
