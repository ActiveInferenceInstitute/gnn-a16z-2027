# GNN Model: Spiky-Specialist Team Assembly

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spiky-Specialist Team Assembly

## ModelAnnotation

A compact categorical Active Inference model of the specialist-hiring thesis in "Why specialists will win in AI-native startups". The decision maker is an AI-native startup founder deciding whom to hire and how to support a spiky specialist with AI leverage. Hidden state s tracks the team configuration in three states: a consensus generalist team (s0), a spiky specialist hired (s1), and an AI-leveraged specialist team (s2). Observations o are noisy readouts of team output: consensus output (o0), a visible specialist edge (o1), and specialist-as-generalist outperformance (o2). Actions u are hire a consensus generalist (u0), hire a spiky specialist (u1), and equip the specialist with AI leverage (u2). The preference vector C favors specialist-as-generalist outperformance over a visible specialist edge and that over consensus output, while D starts mostly in the consensus generalist state. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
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

# A: noisy readout of team output; columns are P(o | s) and sum to 1.
# Observations: o0 = consensus output, o1 = specialist edge visible,
# o2 = specialist-as-generalist outperformance. Hidden states: s0 = consensus generalist team,
# s1 = spiky specialist hired, s2 = AI-leveraged specialist team.
A={
  (0.70, 0.18, 0.08),
  (0.20, 0.64, 0.20),
  (0.10, 0.18, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = hire a consensus generalist, action 1 = hire a spiky specialist,
# action 2 = equip the specialist with AI leverage.
B={
  ( (0.72, 0.28, 0.18),
    (0.20, 0.60, 0.24),
    (0.08, 0.12, 0.58) ),
  ( (0.26, 0.12, 0.05),
    (0.62, 0.68, 0.16),
    (0.12, 0.20, 0.79) ),
  ( (0.64, 0.04, 0.03),
    (0.24, 0.24, 0.08),
    (0.12, 0.72, 0.89) )
}

# C: log preferences that favor specialist-as-generalist outperformance: o0 < o1 < o2.
C={(-2.4, 0.2, 2.8)}

# D: start mostly with a consensus generalist team and little AI leverage.
D={(0.56, 0.28, 0.16)}

# E: habit prior reflects incumbent-style consensus hiring.
E={(0.48, 0.32, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how consensus hiring, a spiky specialist hire, and AI
# leverage move a startup team among consensus, spiky-specialist, and AI-leveraged
# specialist configurations.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16

## Footer

Spiky-Specialist Team Assembly v1 - GNN representation of a16z Big Ideas 2027 idea M30 (Tom Hammer: "Why specialists will win in AI-native startups").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
