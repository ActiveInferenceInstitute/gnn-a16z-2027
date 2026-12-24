# GNN Model: Brain-Interface Translation Cycle

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Brain-Interface Translation Cycle

## ModelAnnotation

A compact categorical Active Inference model of the brain-interface thesis in "The brain’s breakout year". The decision maker is a neurotechnology company or brain-interface developer deciding which modality of the brain translation cycle to advance. Hidden state s tracks translation maturity: fortress closed (s0), early human evidence (s1), or scaled translation (s2). Observations o are noisy readouts of progress: access barrier (o0), early human evidence (o1), and scaled translation (o2). Actions u are advance brain-delivery medicine (u0), advance invasive BCI implants (u1), and advance noninvasive interfaces (u2). The preference vector C favors scaled translation with o2 preferred to o1 preferred to o0, and D starts mostly in the fortress-closed state. The model is an illustrative decision architecture, not an empirical forecast of neurotechnology adoption.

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

# A: noisy readout of brain-interface translation maturity; columns are P(o | s) and sum to 1.
A={
  (0.79, 0.14, 0.04),
  (0.16, 0.74, 0.15),
  (0.05, 0.12, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = advance brain-delivery medicine, action 1 = advance invasive BCI implants, action 2 = advance noninvasive interfaces.
B={
  ( (0.36, 0.06, 0.03),
    (0.56, 0.48, 0.11),
    (0.08, 0.46, 0.86) ),
  ( (0.46, 0.05, 0.02),
    (0.46, 0.37, 0.09),
    (0.08, 0.58, 0.89) ),
  ( (0.42, 0.09, 0.03),
    (0.50, 0.49, 0.14),
    (0.08, 0.42, 0.83) )
}

# C: log preferences that favor scaled translation: o0 < o1 < o2.
C={(-1.4, 0.5, 1.6)}

# D: starts mostly in the fortress-closed state.
D={(0.66, 0.24, 0.10)}

# E: habit leans slightly toward delivery medicine and invasive implants.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# Here B encodes how advancing delivery medicine, invasive BCI implants, or noninvasive
# interfaces moves the brain translation cycle from a closed fortress to scaled translation.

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

Brain-Interface Translation Cycle v1 - GNN representation of a16z Big Ideas 2027 idea M18 (Zak Doric: "The brain’s breakout year").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
