# GNN Model: Specification-First Software Rebuild

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Specification-First Software Rebuild

## ModelAnnotation

This illustrative decision model formalizes the rebuild thesis in "The models that broke our software will rebuild it". A security engineering lead chooses how to remediate a component whose hidden posture is vulnerable legacy code (s[0]), a formal-specification rebuild with machine-checked proofs (s[1]), or isolated un-patchable critical infrastructure (s[2]). Observations are vulnerability or attack exposure (o[0]), a containment boundary holding (o[1]), and a passing security proof (o[2]); the likelihood encodes false containment from segmented legacy (0.23), wrapper-only proofs from isolated systems (0.19), and residual attack exposure even under isolation (0.21). With C = (-2.5, 0.4, 2.3), proof above containment above exposure, the actions are patch vulnerabilities (u[0]), rebuild from a formal specification with proofs (u[1]), and design an isolation mechanism (u[2]); patching sustains proof best (s1->s1 = 0.74) but churns it (s1->s0 = 0.18) and erodes isolation on un-patchable systems (s2->s0 = 0.54), rebuilding converts legacy to proof (s0->s1 = 0.60) but collapses isolated systems (s2->s0 = 0.52), and isolation wraps legacy (s0->s2 = 0.54) and sustains isolation (s2->s2 = 0.74). The prior D = (0.64, 0.12, 0.24) starts mostly in vulnerable legacy code with aging isolated infrastructure, while E = (0.46, 0.30, 0.24) reflects a patch-first security habit; the model is a coarse 3x3x3 illustration, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=vulnerability/attack exposure, o[1]=containment boundary holding, o[2]=security proof passes; cols s[0]=vulnerable legacy code, s[1]=spec-proven rebuild, s[2]=isolated legacy infrastructure
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=patch vulnerabilities, u[1]=rebuild from formal specification, u[2]=design isolation mechanism; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=exposure, o[1]=containment holding, o[2]=proof passes
D[3,1,type=float]       # Prior over hidden states s[0]=vulnerable legacy, s[1]=spec-proven rebuild, s[2]=isolated legacy infrastructure
E[3,type=float]         # Habit prior over actions u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=exposure, o[1]=containment, o[2]=proof
u[1,type=int]           # Chosen action index u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: asymmetric P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=vulnerable legacy code, s[1]=spec-proven rebuild,
# s[2]=isolated legacy infrastructure.
# Observations: o[0]=vulnerability/attack exposure, o[1]=containment boundary
# holding, o[2]=security proof passes.
# Confusions: legacy behind segmentation can look contained (o[1]|s0 = 0.23)
# and shallow checks can look proven (o[2]|s0 = 0.07); an isolation wrapper can
# pass proofs without proving the legacy core (o[2]|s2 = 0.19) while aging
# isolated infrastructure still leaks attack exposure (o[0]|s2 = 0.21) and
# containment holds most but not all of the time (o[1]|s2 = 0.60).
A={
  (0.7, 0.08, 0.21),
  (0.23, 0.16, 0.6),
  (0.07, 0.76, 0.19)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=patch vulnerabilities: high inertia on legacy (s0->s0 = 0.70),
# sustains a proof best at s1 but even patches churn proofs
# (s1->s1 = 0.74, s1->s0 = 0.18, s1->s2 = 0.08), and attempting to patch
# un-patchable isolated infrastructure erodes the boundary back to legacy
# (s2->s0 = 0.54, s2->s2 = 0.36).
# Action u[1]=rebuild from formal specification: converts legacy into a proof
# (s0->s1 = 0.60, s0->s2 = 0.12), churns proven code when repeated
# (s1->s0 = 0.32, s1->s1 = 0.56), and risks collapsing un-upgradable isolated
# infrastructure back to legacy (s2->s0 = 0.52, s2->s1 = 0.14).
# Action u[2]=design isolation mechanism: wraps legacy into isolation
# (s0->s2 = 0.54, s0->s0 = 0.36), is mostly a redundant distraction on proven
# code (s1->s1 = 0.66, s1->s0 = 0.16, s1->s2 = 0.18), and sustains isolated
# infrastructure (s2->s2 = 0.74, s2->s0 = 0.14).
B={
  (     (0.7, 0.18, 0.54),
    (0.12, 0.74, 0.1),
    (0.18, 0.08, 0.36) ),
  (     (0.28, 0.32, 0.52),
    (0.6, 0.56, 0.14),
    (0.12, 0.12, 0.34) ),
  (     (0.36, 0.16, 0.14),
    (0.1, 0.66, 0.12),
    (0.54, 0.18, 0.74) )
}

# C: log preferences favor a proof-verified posture: o[0] exposure < o[1]
# containment < o[2] proof.
C={(-2.5, 0.4, 2.3)}

# D: start mostly in vulnerable legacy code (0.64), with 0.12 already
# spec-proven and 0.24 aging isolated infrastructure.
D={(0.64, 0.12, 0.24)}

# E: habit prior leans toward patching first, with secondary rebuilding and
# isolation habits.
E={(0.46, 0.3, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# observations [o0=exposure, o1=containment holding, o2=proof passes]
# for hidden states [s0=vulnerable legacy code, s1=spec-proven rebuild, s2=isolated legacy infrastructure].
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.5, 0.4, 2.3) substituted:
#   EU(u) = -2.5 q(o0|u) + 0.4 q(o1|u) + 2.3 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.46, 0.3, 0.24):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: patching is the sustaining move on a proven component but cannot
# escape legacy and erodes isolation on un-patchable systems; rebuilding is the
# route from legacy to proof but churns proven code and risks collapsing
# isolated infrastructure; isolation is the alternative terminal posture for
# un-upgradable systems.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M25.json
# and the manuscript table.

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
gamma: 16.0

## Footer

Specification-First Software Rebuild v1.5 (v5 scholarship enrichment) - GNN representation of a16z Big Ideas 2027 idea M25 (Dan Boneh, Ittai Abraham: "The models that broke our software will rebuild it").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
