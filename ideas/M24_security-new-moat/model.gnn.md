# GNN Model: Trust-Moat Investment Game

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Trust-Moat Investment Game

## ModelAnnotation

A compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat". The decision maker is an enterprise software vendor's CEO or leadership team choosing among relying on obscurity (u0), investing in security hardening (u1), or competing on features (u2). Hidden state s[0..2] tracks the vendor's position: exposed and distrusted (s0), investing in security (s1), or trust moat established (s2), while noisy market and security signals o[0..2] read out a breach or trust loss (o0), hardening visible but unproven (o1), or a trusted protector (o2). The log-preference vector C ranks a trusted protector above visible but unproven hardening above a breach or trust loss, and the prior D starts mostly on the exposed state because most systems were historically protected by obscurity. Because customer trust is only inferred indirectly from market signals and attack outcomes, the agent must update its belief about its position and decide when to keep investing versus when to capitalize on an established moat. The intended adaptive policy invests in security hardening while exposed or still hardening, then shifts to competing on features once a trust moat is established, falling back to security investment when attacks erode the moat. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the security market.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established
o[3,1,type=int]         # Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector
u[1,type=int]           # Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features
π[3,type=float]         # Policy over the three actions (u0, u1, u2)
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

# A: noisy readout of vendor trust and security position; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.71, 0.15, 0.04),
  (0.24, 0.64, 0.17),
  (0.05, 0.21, 0.79)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = rely on obscurity, action 1 = invest in security hardening, action 2 = compete on features.
# u0 (obscurity) erodes trust and leaves an exposed or hardening vendor vulnerable under cheap AI attacks.
# u1 (security investment) moves an exposed vendor into hardening and a hardening vendor into a trust moat.
# u2 (feature competition) best capitalizes an established trust moat, but stalls or erodes an exposed vendor.
B={
  ( (0.78, 0.40, 0.25),
    (0.17, 0.45, 0.45),
    (0.05, 0.15, 0.30) ),
  ( (0.10, 0.05, 0.05),
    (0.70, 0.20, 0.25),
    (0.20, 0.75, 0.70) ),
  ( (0.30, 0.10, 0.03),
    (0.55, 0.50, 0.20),
    (0.15, 0.40, 0.77) )
}

# C: log-preferences over observations o0 < o1 < o2 (breach < hardening visible < trusted protector).
C={(-2.5, 0.0, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly exposed and distrusted, before security investment.
D={(0.55, 0.25, 0.20)}

# E: habit prior over actions; leans toward competing on features and underinvesting in security.
E={(0.38, 0.30, 0.32)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),
#   with q(s_0) initialized from D.
# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].
# Epistemic value (expected state information gain): IG(u) = I(S'; O)
#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).
# The pragmatic term rewards a trusted-protector position (o2); the epistemic term rewards
# security investments that reveal hardening progress and resolve trust uncertainty.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16
gamma: 16.0

## Footer

Trust-Moat Investment Game v2 - GNN representation of a16z Big Ideas 2027 idea M24 (Joel de la Garza: "Security is the New Moat").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
