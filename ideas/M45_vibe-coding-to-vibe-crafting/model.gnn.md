# GNN Model: Taste-Details Craft Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Taste-Details Craft Loop

## ModelAnnotation

A compact categorical Active Inference model of the shift from vibe-coding to vibe-crafting in "We move from vibe-coding to vibe-crafting". The decision maker is an AI-assisted maker choosing among accepting the default output (u0), pushing the model out of its default register (u1), and carving and finishing details (u2). Hidden states s track the draft's position in the craft loop: default AI output (s0), details in progress (s1), and crafted work (s2). Observations o are noisy signals of slop (o0), iteration (o1), and finished craft (o2). Preference C favors o2 over o1 over o0, and the model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of draft craft quality; columns are P(o | s) and sum to 1.
A={
  (0.80, 0.15, 0.05),
  (0.13, 0.68, 0.22),
  (0.07, 0.17, 0.73)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = accept default output, action 1 = push model out of default, action 2 = carve and finish details.
B={
  ( (0.85, 0.15, 0.03),
    (0.12, 0.70, 0.12),
    (0.03, 0.15, 0.85) ),
  ( (0.25, 0.10, 0.05),
    (0.60, 0.35, 0.25),
    (0.15, 0.55, 0.70) ),
  ( (0.55, 0.05, 0.03),
    (0.25, 0.20, 0.07),
    (0.20, 0.75, 0.90) )
}

# C: log preferences that favor finished craft: o0 < o1 < o2.
C={(-2.3, -0.2, 2.5)}

# D: start in the default AI output register.
D={(0.60, 0.30, 0.10)}

# E: habit prior leans toward accepting the model's default output.
E={(0.50, 0.30, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# B encodes how accepting the default, pushing the model, and carving details move a draft from generic output to finished craft.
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

Taste-Details Craft Loop v1 - GNN representation of a16z Big Ideas 2027 idea M45 (Robert Hackett: "We move from vibe-coding to vibe-crafting").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
