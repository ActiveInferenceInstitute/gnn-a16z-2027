# GNN Model: Specification-First Software Rebuild

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Specification-First Software Rebuild

## ModelAnnotation

A compact categorical Active Inference model of the software-rebuild thesis in "The models that broke our software will rebuild it". The decision maker is a security engineering lead choosing how to remediate a vulnerable component in the computing stack. Hidden state s tracks the remediation posture with three states: vulnerable legacy code (s0), a spec-proven rebuild (s1), and isolated legacy infrastructure that cannot be patched (s2). Observations o are noisy readouts of security status: vulnerability or attack exposure (o0), a containment boundary holding around legacy infrastructure (o1), and a security proof passing for rebuilt code (o2). Actions u are patch vulnerabilities (u0), rebuild from a formal specification with proofs (u1), and design an isolation mechanism (u2). The preference vector C favors a passing security proof over containment, and containment over exposure, while D starts mostly in vulnerable legacy code. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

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

# A: noisy readout of remediation posture; columns are P(o | s) and sum to 1.
# Observations: o0 = vulnerability/attack exposure, o1 = containment boundary holding,
# o2 = security proof passes. Hidden states: s0 = vulnerable legacy code,
# s1 = spec-proven rebuild, s2 = isolated legacy infrastructure.
A={
  (0.78, 0.06, 0.10),
  (0.14, 0.14, 0.72),
  (0.08, 0.80, 0.18)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = patch vulnerabilities, action 1 = rebuild from formal specification,
# action 2 = design isolation mechanism.
B={
  ( (0.68, 0.08, 0.12),
    (0.24, 0.86, 0.10),
    (0.08, 0.06, 0.78) ),
  ( (0.18, 0.04, 0.06),
    (0.74, 0.90, 0.16),
    (0.08, 0.06, 0.78) ),
  ( (0.26, 0.05, 0.05),
    (0.12, 0.83, 0.05),
    (0.62, 0.12, 0.90) )
}

# C: log preferences that favor proof-verified security: o0 < o1 < o2.
C={(-2.6, 0.0, 2.4)}

# D: start mostly in vulnerable legacy code with some isolated critical infrastructure.
D={(0.72, 0.08, 0.20)}

# E: habit prior leans toward incremental patching.
E={(0.50, 0.26, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how patching, spec-first rebuilding, and isolation move a
# component among the vulnerable, spec-proven, and isolated remediation postures.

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

Specification-First Software Rebuild v1 - GNN representation of a16z Big Ideas 2027 idea M25 (Dan Boneh, Ittai Abraham: "The models that broke our software will rebuild it").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
