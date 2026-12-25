# GNN Model: Specification-First Software Rebuild

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Specification-First Software Rebuild

## ModelAnnotation

This decision model formalizes the software-rebuild thesis in "The models that broke our software will rebuild it". A security engineering lead chooses how to remediate a component whose true posture is hidden: vulnerable legacy code (s[0]), a formal-specification rebuild with machine-checked proofs (s[1]), or isolated un-patchable critical infrastructure (s[2]). Observations name the defensive signal: vulnerability or attack exposure (o[0]), a containment boundary holding (o[1]), or a passing security proof (o[2]), with C = (-2.0, 0.2, 1.8) ranking proof above containment above exposure. The actions are patch vulnerabilities (u[0]), rebuild from a formal specification with proofs (u[1]), and design an isolation mechanism (u[2]); patching sustains a proven component but erodes isolation over un-patchable legacy, rebuilding turns legacy code into a proof at the risk of churning proven code or failing on un-upgradable infrastructure, and isolation is the route into and sustainer of the isolated posture. The prior D = (0.66, 0.14, 0.20) starts mostly in vulnerable legacy code with a minority already spec-proven or isolated, and the lead must infer posture because exposure, containment, and proof readouts are noisy and cross-contaminated. The designed policy rebuilds from specification when legacy vulnerability is believed, patches to sustain a proof, and designs or maintains isolation when containment is believed; the entire construction is a coarse 3x3x3 illustration rather than a forecast.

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

# A: noisy likelihood P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=vulnerable legacy code, s[1]=spec-proven rebuild,
# s[2]=isolated legacy infrastructure.
# Observations: o[0]=vulnerability/attack exposure, o[1]=containment boundary
# holding, o[2]=security proof passes.
A={
  (0.72, 0.12, 0.10),
  (0.20, 0.10, 0.74),
  (0.08, 0.78, 0.16)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=patch vulnerabilities: stalls on vulnerable legacy (s0->s0 = 0.74),
# sustains a spec-proven rebuild with some drift (s1->s1 = 0.68), and erodes an
# isolation boundary when patching un-patchable infrastructure (s2->s0 = 0.46).
# Action u[1]=rebuild from formal specification: converts vulnerable legacy into
# a proof (s0->s1 = 0.50) while over-rebuilding churns proven code
# (s1->s0 = 0.36) and attempting to rewrite un-upgradable isolated infrastructure
# risks collapse back to legacy (s2->s0 = 0.46).
# Action u[2]=design isolation mechanism: contains vulnerable legacy
# (s0->s2 = 0.46), is wasteful on proven code (s1->s1 = 0.48), and sustains an
# isolation boundary (s2->s2 = 0.64).
B={
  ( (0.74, 0.22, 0.46),
    (0.12, 0.68, 0.18),
    (0.14, 0.10, 0.36) ),
  ( (0.34, 0.36, 0.46),
    (0.50, 0.46, 0.18),
    (0.16, 0.18, 0.36) ),
  ( (0.42, 0.28, 0.16),
    (0.12, 0.48, 0.20),
    (0.46, 0.24, 0.64) )
}

# C: log preferences favor a proof-verified posture: o[0] exposure < o[1]
# containment < o[2] proof.
C={(-2.0, 0.2, 1.8)}

# D: start mostly in vulnerable legacy code (0.66), with 0.14 already
# spec-proven and 0.20 already isolated.
D={(0.66, 0.14, 0.20)}

# E: mild habit prior, nearly symmetric across remediation modes.
E={(0.34, 0.34, 0.32)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=exposure, o[1]=containment, o[2]=proof, for s[0]=vulnerable legacy,
# s[1]=spec-proven rebuild, s[2]=isolated legacy infrastructure.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.0, 0.2, 1.8) substituted:
#   EU(u) = -2.0 q(o0|u) + 0.2 q(o1|u) + 1.8 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.34, 0.34, 0.32):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[0]=exposure and
# q(s)=(0.928, 0.033, 0.039):
#   u0 patch:   EU=-0.693, IG=0.252, neg-EFE=-0.441, q(pi)=~0.000
#   u1 rebuild: EU= 0.182, IG=0.353, neg-EFE= 0.534, q(pi)=0.999
#   u2 isolate: EU=-0.241, IG=0.315, neg-EFE= 0.075, q(pi)=~0.001
# Across a 21x21 belief-simplex grid, u1 rebuild is neg-EFE-optimal on 96/231
# points (highest IG on 160/231, mean IG 0.362), u2 isolation on 105/231
# (IG-maximal on 49/231), and u0 patch on 30/231 (IG-maximal on 22/231).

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

Specification-First Software Rebuild v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M25 (Dan Boneh, Ittai Abraham: "The models that broke our software will rebuild it").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
