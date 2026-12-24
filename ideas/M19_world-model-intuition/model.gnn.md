# GNN Model: Inverse-Question World Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Inverse-Question World Model

## ModelAnnotation

A compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer". The decision maker is a scientific research lead who can run a forward simulation (u0), ask the AI world model an inverse question such as "What would make this happen?" (u1), or run a fast physical check on the candidate answer (u2). Hidden state s tracks how far an answer has been grounded: an unverified guess (s0), a checkable candidate (s1), or a verified insight (s2). Observations o are noisy readouts of grounding status: an ungrounded answer (o0), a testable lead (o1), and a verified answer (o2). The preference vector C favors verified answers over testable leads over ungrounded answers, and D starts mostly on the unverified-guess state because a world model's intuition must still be checked against the physical world. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of grounding status; columns are P(o | s) and sum to 1.
A={
  (0.72, 0.18, 0.04),
  (0.23, 0.68, 0.16),
  (0.05, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = forward simulation, action 1 = inverse question, action 2 = fast physical check.
B={
  ( (0.65, 0.20, 0.05),
    (0.30, 0.60, 0.15),
    (0.05, 0.20, 0.80) ),
  ( (0.25, 0.10, 0.05),
    (0.65, 0.50, 0.15),
    (0.10, 0.40, 0.80) ),
  ( (0.15, 0.05, 0.02),
    (0.35, 0.20, 0.08),
    (0.50, 0.75, 0.90) )
}

# C: log preferences that favor verified answers: o0 < o1 < o2.
C={(-2.0, 0.5, 2.5)}

# D: start mostly on an unverified guess with some checkable candidates.
D={(0.60, 0.30, 0.10)}

# E: habit leans slightly toward conventional forward simulation.
E={(0.45, 0.30, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that inverse questions cheaply produce checkable candidates while fast physical checks convert candidates into verified insights.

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

Inverse-Question World Model v1 - GNN representation of a16z Big Ideas 2027 idea M19 (Scott Duke Kominers: "AI will start to see straight to the answer").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
