# GNN Model: Conversational Offline Marketplace

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Conversational Offline Marketplace

## ModelAnnotation

A compact categorical Active Inference model of the offline-world-online thesis in "AI will bring the rest of the offline world online", whose decision maker is an AI procurement agent choosing between requiring formal vendor onboarding, contacting vendors on existing channels, and coordinating a purchase with existing tools. Hidden state s tracks the transaction state: offline unlisted supply (s0), conversational quote in progress (s1), or coordinated offline purchase (s2), while observations o are noisy readouts: unlisted or stalled response (o0), quote and availability gathered (o1), or purchase completed with offline vendor (o2). Actions u are require formal onboarding (u0), contact on existing channels (u1), and coordinate purchase (u2). The preference vector C favors completed offline purchases (o2 > o1 > o0), and D starts mostly offline unlisted because a huge part of the economy never moved onto online platforms. This is a coarse illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the offline transaction state; columns are P(o | s) and sum to 1.
A={
  (0.81, 0.15, 0.05),
  (0.15, 0.69, 0.17),
  (0.04, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = require formal onboarding, action 1 = contact on existing channels, action 2 = coordinate purchase.
B={
  ( (0.78, 0.38, 0.25),
    (0.15, 0.45, 0.35),
    (0.07, 0.17, 0.40) ),
  ( (0.18, 0.06, 0.04),
    (0.64, 0.58, 0.26),
    (0.18, 0.36, 0.70) ),
  ( (0.36, 0.06, 0.03),
    (0.42, 0.28, 0.12),
    (0.22, 0.66, 0.85) )
}

# C: log preferences that favor a completed offline purchase: o0 < o1 < o2.
C={(-2.1, 0.7, 2.1)}

# D: start in the offline unlisted state, since much of the economy never onboarded.
D={(0.70, 0.22, 0.08)}

# E: habit prior favors requiring formal onboarding as past marketplaces did.
E={(0.46, 0.34, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# B for this idea separates requiring onboarding, contacting vendors on existing channels, and coordinating a conversational purchase.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=14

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
num_timesteps: 14

## Footer

Conversational Offline Marketplace v1 - GNN representation of a16z Big Ideas 2027 idea M42 (Kenan Saleh, Speedrun: "AI will bring the rest of the offline world online").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
