# GNN Model: Phase-Infinity Evidence Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

A compact categorical Active Inference model of the science-services convergence in "Phase ∞: The science + services convergence". The decision maker is a healthcare product or services company leader deciding whether to stay siloed, mine real-world data, or productize the Phase ∞ bridge between science and services. Hidden state s tracks the state of the evidence loop: siloed handoff (s0), real-world signal captured (s1), or perpetual evidence-generation machine (s2). Observations o are noisy readouts of evidence quality: blind handoff (o0), real-world signal (o1), and validated real-world evidence (o2). Actions u are keep siloed handoff (u0), mine real-world data (u1), and build the Phase ∞ bridge (u2). The preference vector C favors validated real-world evidence with o2 preferred to o1 preferred to o0, and D starts mostly in the siloed-handoff state. The model is an illustrative decision architecture, not an empirical forecast of healthcare market structure.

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

# A: noisy readout of the science-services evidence loop stage; columns are P(o | s) and sum to 1.
A={
  (0.80, 0.13, 0.04),
  (0.15, 0.73, 0.16),
  (0.05, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = keep siloed handoff, action 1 = mine real-world data, action 2 = build Phase infinity bridge.
B={
  ( (0.86, 0.28, 0.10),
    (0.10, 0.62, 0.22),
    (0.04, 0.10, 0.68) ),
  ( (0.40, 0.08, 0.03),
    (0.52, 0.50, 0.12),
    (0.08, 0.42, 0.85) ),
  ( (0.44, 0.05, 0.02),
    (0.44, 0.37, 0.08),
    (0.12, 0.58, 0.90) )
}

# C: log preferences that favor validated real-world evidence: o0 < o1 < o2.
C={(-1.7, 0.3, 1.8)}

# D: starts mostly in the siloed-handoff state described as today's default.
D={(0.62, 0.26, 0.12)}

# E: habit leans toward the familiar siloed product handoff.
E={(0.46, 0.30, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# Here B encodes how staying siloed, mining real-world data, or building the Phase infinity
# bridge moves a company around the science-services evidence loop.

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

Phase-Infinity Evidence Loop v1 - GNN representation of a16z Big Ideas 2027 idea M16 (Julie Yoo: "Phase ∞: The science + services convergence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
