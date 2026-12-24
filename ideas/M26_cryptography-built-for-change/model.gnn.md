# GNN Model: Crypto-Agility Upgrade Planner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Crypto-Agility Upgrade Planner

## ModelAnnotation

A compact categorical Active Inference model of the cryptography-for-change thesis in "Cryptography gets built for change". The decision maker is a cryptography platform owner or security architect deciding how to harden a deployed cryptographic system against assumption failure. Hidden state s tracks the deployment's design posture across three states: a rigid assumption-bound design (s0), a hardened but not agile design (s1), and an agile and resilient design with flexible hardware (s2). Observations o are noisy readouts of assumption risk: assumption under stress (o0), a hedge absorbing pressure (o1), and an upgrade absorbed cleanly (o2). Actions u are widen security margins (u0), layer defense in depth (u1), and build agility and flexible hardware (u2). The preference vector C favors cleanly absorbed changes over hedges and hedges over stress, and D starts mostly in the rigid assumption-bound state. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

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

# A: noisy readout of assumption risk; columns are P(o | s) and sum to 1.
# Observations: o0 = assumption under stress, o1 = hedge absorbing pressure,
# o2 = upgrade absorbed cleanly. Hidden states: s0 = rigid assumption-bound design,
# s1 = hardened but not agile, s2 = agile and resilient design.
A={
  (0.60, 0.20, 0.08),
  (0.28, 0.64, 0.24),
  (0.12, 0.16, 0.68)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = widen security margins, action 1 = layer defense in depth,
# action 2 = build agility and flexible hardware.
B={
  ( (0.52, 0.16, 0.04),
    (0.42, 0.78, 0.10),
    (0.06, 0.06, 0.86) ),
  ( (0.24, 0.08, 0.03),
    (0.66, 0.78, 0.11),
    (0.10, 0.14, 0.86) ),
  ( (0.12, 0.06, 0.02),
    (0.24, 0.28, 0.06),
    (0.64, 0.66, 0.92) )
}

# C: log preferences that favor absorbed upgrades: o0 < o1 < o2.
C={(-2.2, 0.1, 2.7)}

# D: start mostly in the rigid assumption-bound design left alone for decades.
D={(0.66, 0.24, 0.10)}

# E: habit prior leans toward widening margins on the current design.
E={(0.54, 0.26, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how margins, layered defenses, and algorithm agility with
# flexible hardware move a cryptosystem from rigid to hardened to agile postures.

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

Crypto-Agility Upgrade Planner v1 - GNN representation of a16z Big Ideas 2027 idea M26 (Ittai Abraham, Justin Thaler: "Cryptography gets built for change").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
