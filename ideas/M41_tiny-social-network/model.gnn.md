# GNN Model: Tiny-Network Trust Filter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Tiny-Network Trust Filter

## ModelAnnotation

A compact categorical Active Inference model of the tiny social network thesis in "The rise of the tiny social network", whose decision maker is a person or tiny-network product choosing between broadcasting for reach, scrolling the global feed, and sharing within a small trusted circle. Hidden state s tracks relationship context: stranger or broadcast context (s0), ambiguous acquaintance context (s1), or trusted-circle context (s2), while observations o are noisy readouts: attention-grabbing noise (o0), useful information (o1), or decisive trusted signal (o2). Actions u are expand reach and broadcast (u0), scroll the global feed (u1), and share within tiny circle (u2). The preference vector C favors decisive trusted signals (o2 > o1 > o0), and D starts mostly in stranger and acquaintance contexts because past social products rewarded expanding reach. This is a coarse illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of relationship context; columns are P(o | s) and sum to 1.
A={
  (0.74, 0.20, 0.06),
  (0.20, 0.64, 0.15),
  (0.06, 0.16, 0.79)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = expand reach and broadcast, action 1 = scroll the global feed, action 2 = share within tiny circle.
B={
  ( (0.82, 0.50, 0.36),
    (0.13, 0.37, 0.39),
    (0.05, 0.13, 0.25) ),
  ( (0.76, 0.40, 0.22),
    (0.18, 0.46, 0.38),
    (0.06, 0.14, 0.40) ),
  ( (0.28, 0.09, 0.04),
    (0.48, 0.43, 0.18),
    (0.24, 0.48, 0.78) )
}

# C: log preferences that favor decisive signals from trusted relationships: o0 < o1 < o2.
C={(-2.6, 0.3, 2.3)}

# D: start mostly in stranger and acquaintance contexts after fifteen years of reach rewards.
D={(0.48, 0.36, 0.16)}

# E: habit prior favors broad reach and global-feed consumption.
E={(0.48, 0.34, 0.18)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# B for this idea separates broadcasting for reach, global-feed scrolling, and tiny-circle sharing that accumulates trusted context.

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

Tiny-Network Trust Filter v1 - GNN representation of a16z Big Ideas 2027 idea M41 (Joshua Lu, Speedrun: "The rise of the tiny social network").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
