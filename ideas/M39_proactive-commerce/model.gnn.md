# GNN Model: Pre-Intent Proactive Commerce

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Pre-Intent Proactive Commerce

## ModelAnnotation

A compact categorical Active Inference model of the proactive commerce thesis in "Agents and devices unlock ‘proactive commerce’: buy before you ask", whose decision maker is a proactive shopping agent deciding whether to wait for an explicit request, suggest a product from device signals, or buy proactively from an inferred need. Hidden state s tracks context sufficiency: under-informed context (s0), signal-rich ambiguous need (s1), or inferred need confirmed (s2), while observations o are noisy readouts: mismatched or uncertain need (o0), plausible product suggestion (o1), or well-matched proactive purchase (o2). Actions u are wait for explicit request (u0), suggest from device signals (u1), and buy proactively (u2). The preference vector C favors well-matched proactive purchases (o2 > o1 > o0), and D starts mostly under-informed because agents are only as good as the context they have. This is a coarse illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of context sufficiency; columns are P(o | s) and sum to 1.
A={
  (0.79, 0.13, 0.05),
  (0.17, 0.69, 0.15),
  (0.04, 0.18, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = wait for explicit request, action 1 = suggest from device signals, action 2 = buy proactively.
B={
  ( (0.84, 0.45, 0.20),
    (0.12, 0.45, 0.40),
    (0.04, 0.10, 0.40) ),
  ( (0.30, 0.08, 0.05),
    (0.58, 0.60, 0.35),
    (0.12, 0.32, 0.60) ),
  ( (0.42, 0.10, 0.04),
    (0.38, 0.35, 0.16),
    (0.20, 0.55, 0.80) )
}

# C: log preferences that favor well-matched proactive purchases: o0 < o1 < o2.
C={(-1.8, 0.2, 2.6)}

# D: start under-informed, since agents are only as good as the context they have.
D={(0.50, 0.35, 0.15)}

# E: habit prior favors waiting for explicit requests in a chat window.
E={(0.55, 0.28, 0.17)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# B for this idea separates waiting for explicit requests, suggesting from device signals, and proactive buying from inferred need.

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

Pre-Intent Proactive Commerce v1 - GNN representation of a16z Big Ideas 2027 idea M39 (Noah Levine, Frontier: "Agents and devices unlock ‘proactive commerce’: buy before you ask").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
