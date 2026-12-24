# GNN Model: Spec-Led Verification Workflow

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spec-Led Verification Workflow

## ModelAnnotation

A compact categorical Active Inference model of the AI-native verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". The decision maker is a software team lead choosing how a component is specified, implemented, and verified. Hidden state s tracks the workflow posture in three states: unverified AI-generated code (s0), a machine-checked implementation (s1), and a reviewed reusable specification (s2). Observations o are noisy readouts of verification status: a bug or spec gap (o0), a proof check succeeding (o1), and a spec adopted and reviewed (o2). Actions u are ship AI-written code unverified (u0), generate an implementation and proof (u1), and author and gatekeep a reusable spec (u2). The preference vector C favors a reviewed reusable specification over a passing proof and a passing proof over bugs, while D starts mostly in unverified AI-generated code. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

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

# A: noisy readout of verification status; columns are P(o | s) and sum to 1.
# Observations: o0 = bug or spec gap, o1 = proof check succeeds,
# o2 = spec adopted and reviewed. Hidden states: s0 = unverified AI-generated code,
# s1 = machine-checked implementation, s2 = reviewed reusable specification.
A={
  (0.68, 0.14, 0.10),
  (0.20, 0.70, 0.18),
  (0.12, 0.16, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ship AI-written code unverified, action 1 = generate implementation and proof,
# action 2 = author and gatekeep reusable spec.
B={
  ( (0.74, 0.18, 0.14),
    (0.18, 0.70, 0.18),
    (0.08, 0.12, 0.68) ),
  ( (0.20, 0.06, 0.04),
    (0.70, 0.84, 0.14),
    (0.10, 0.10, 0.82) ),
  ( (0.16, 0.05, 0.03),
    (0.22, 0.25, 0.07),
    (0.62, 0.70, 0.90) )
}

# C: log preferences that favor reviewed reusable specs: o0 < o1 < o2.
C={(-2.8, 0.2, 2.2)}

# D: start mostly in unverified AI-generated code under code-volume pressure.
D={(0.62, 0.23, 0.15)}

# E: habit prior leans toward shipping AI-written code directly.
E={(0.52, 0.28, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how unverified shipping, proof-producing implementation, and
# reusable spec authoring shift a workflow among unverified, machine-checked, and
# reviewed-specification postures.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10

## Footer

Spec-Led Verification Workflow v1 - GNN representation of a16z Big Ideas 2027 idea M27 (Joachim Neu: "AI-native programming changes how we design and verify software (but leave more room for human programmers)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
