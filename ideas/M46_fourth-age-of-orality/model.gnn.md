# GNN Model: Voice-to-Writing Thought Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Voice-to-Writing Thought Loop

## ModelAnnotation

A compact categorical Active Inference model of the fourth age of orality in "We're entering the fourth age of orality". The decision maker is a thinker or writer choosing among dictating freely (u0), letting the machine compose (u1), and stepping back and editing (u2). Hidden states s track whether thought is spoken (s0), machine-mediated writing (s1), or analytically distanced writing (s2). Observations o are noisy signals of raw oral output (o0), machine-mediated output (o1), and analytical distance (o2). Preference C favors o2 over o1 over o0, and the model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the thought form; columns are P(o | s) and sum to 1.
A={
  (0.79, 0.13, 0.06),
  (0.14, 0.71, 0.19),
  (0.07, 0.16, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = dictate freely, action 1 = let the machine compose, action 2 = step back and edit.
B={
  ( (0.75, 0.35, 0.15),
    (0.20, 0.55, 0.20),
    (0.05, 0.10, 0.65) ),
  ( (0.20, 0.10, 0.05),
    (0.65, 0.60, 0.30),
    (0.15, 0.30, 0.65) ),
  ( (0.20, 0.05, 0.03),
    (0.30, 0.25, 0.10),
    (0.50, 0.70, 0.87) )
}

# C: log preferences that favor analytical distance: o0 < o1 < o2.
C={(-1.8, 0.3, 1.5)}

# D: start mostly in spoken thought as voice-first writing spreads.
D={(0.55, 0.25, 0.20)}

# E: habit prior leans toward voice-first dictation.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# B encodes how free dictation stays oral, machine mediation forms machine-mediated writing, and stepping back and editing yields analytical distance.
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

Voice-to-Writing Thought Loop v1 - GNN representation of a16z Big Ideas 2027 idea M46 (Tim Sullivan: "We’re entering the fourth age of orality").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
