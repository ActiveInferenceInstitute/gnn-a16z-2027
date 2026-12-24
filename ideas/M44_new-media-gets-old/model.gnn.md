# GNN Model: Media-Cycle Position Tracker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Media-Cycle Position Tracker

## ModelAnnotation

A compact categorical Active Inference model of the media-cycle thesis in "New media gets old (and that's a good thing)". The decision maker is a media creator or strategy lead choosing among riding the current format (u0), explaining and democratizing it (u1), and recycling or pioneering the next format (u2). Hidden states s track a format's cycle position: emerging (s0), at the cycle apex (s1), and democratized and renewed (s2). Observations o are noisy signals of novelty (o0), apex saturation (o1), and democratization and renewal (o2). Preference C favors o2 over o1 over o0, consistent with the essay's claim that getting old is good, and the model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of a media format's cycle position; columns are P(o | s) and sum to 1.
A={
  (0.76, 0.17, 0.07),
  (0.16, 0.72, 0.15),
  (0.08, 0.11, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ride the current format, action 1 = explain and democratize, action 2 = recycle and pioneer.
B={
  ( (0.45, 0.05, 0.15),
    (0.45, 0.75, 0.25),
    (0.10, 0.20, 0.60) ),
  ( (0.30, 0.05, 0.10),
    (0.55, 0.45, 0.25),
    (0.15, 0.50, 0.65) ),
  ( (0.40, 0.10, 0.50),
    (0.35, 0.30, 0.25),
    (0.25, 0.60, 0.25) )
}

# C: log preferences that favor democratization and renewal: o0 < o1 < o2.
C={(-1.5, 0.1, 1.9)}

# D: start at the apex of the current new media cycle.
D={(0.20, 0.60, 0.20)}

# E: habit prior leans toward riding the current format before explaining or recycling.
E={(0.40, 0.30, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# B encodes how riding a format holds its cycle position, explaining democratizes it, and recycling turns renewal into a new emerging cycle.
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

Media-Cycle Position Tracker v1 - GNN representation of a16z Big Ideas 2027 idea M44 (Elena Burger: "New media gets old (and that’s a good thing)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
