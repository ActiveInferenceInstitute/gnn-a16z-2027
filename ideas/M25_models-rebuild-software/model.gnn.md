# GNN Model: Specification-First Software Rebuild

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Specification-First Software Rebuild

## ModelAnnotation

A compact categorical Active Inference model of the software-rebuild thesis in "The models that broke our software will rebuild it". The decision maker is a security engineering lead choosing how to remediate a component whose true posture is only partially observed. Hidden state s tracks the remediation posture: vulnerable legacy code (s[0]), a formally specified rebuild whose security properties are machine-checked (s[1]), and critical legacy infrastructure protected by designed isolation (s[2]). Observations o are noisy readouts of security status: vulnerability or attack exposure (o[0]), a containment boundary holding (o[1]), and a security proof passing (o[2]). Actions u are patch discovered vulnerabilities (u[0]), rebuild the component from a formal specification with proofs (u[1]), and design an isolation mechanism for infrastructure that cannot be patched (u[2]). The preference vector C ranks proofs above containment above exposure (o[0] < o[1] < o[2]), the prior D starts mostly in vulnerable legacy code with a minority already isolated, and inference is required because the lead sees noisy exposure, containment, or proof signals rather than the posture itself. The designed adaptive policy contains vulnerable legacy code with isolation first, rebuilds the contained system from a formal specification once containment is believed, and sustains the resulting proof with incremental patching, returning to isolation whenever new exposure evidence revives the vulnerable posture. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=exposure, o[1]=containment holding, o[2]=proof passes; cols s[0]=vulnerable legacy, s[1]=spec-proven rebuild, s[2]=isolated infrastructure
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=exposure, o[1]=containment, o[2]=proof
D[3,1,type=float]       # Prior over hidden states s[0]=vulnerable legacy, s[1]=spec-proven rebuild, s[2]=isolated legacy infrastructure
E[3,type=float]         # Habit prior over actions u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=exposure, o[1]=containment, o[2]=proof
u[1,type=int]           # Chosen action index u[0]=patch, u[1]=rebuild, u[2]=isolate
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

# A: noisy readout of remediation posture; columns are P(o|s) and sum to 1.
# Hidden states: s[0]=vulnerable legacy code, s[1]=spec-proven rebuild,
# s[2]=isolated legacy infrastructure.
# Observations: o[0]=vulnerability/attack exposure, o[1]=containment boundary
# holding, o[2]=security proof passes.
A={
  (0.82, 0.08, 0.10),
  (0.10, 0.10, 0.78),
  (0.08, 0.82, 0.12)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=patch vulnerabilities: incremental maintenance that sustains a proven
# rebuild (s[1]->s[1] = 0.90), leaves vulnerable legacy code vulnerable
# (s[0]->s[0] = 0.84), and erodes an isolation boundary by patching what cannot be
# patched (s[2]->s[0] = 0.60).
# Action u[1]=rebuild from formal specification: stalls on un-triaged legacy code
# (s[0]->s[0] = 0.76), churns an already proven component (s[1]->s[0] = 0.28), and
# converts contained legacy infrastructure into a spec-proven rebuild
# (s[2]->s[1] = 0.58).
# Action u[2]=design isolation mechanism: the route out of vulnerable legacy code
# (s[0]->s[2] = 0.78), wasteful on already-proven code (s[1]->s[1] = 0.50), and the
# action that sustains an isolation boundary (s[2]->s[2] = 0.88).
B={
  ( (0.84, 0.05, 0.60),
    (0.10, 0.90, 0.06),
    (0.06, 0.05, 0.34) ),
  ( (0.76, 0.28, 0.10),
    (0.14, 0.62, 0.58),
    (0.10, 0.10, 0.32) ),
  ( (0.10, 0.16, 0.04),
    (0.12, 0.50, 0.08),
    (0.78, 0.34, 0.88) )
}

# C: log preferences favor proof-verified security: o[0] exposure < o[1]
# containment < o[2] proof.
C={(-2.0, 0.2, 1.8)}

# D: start mostly in vulnerable legacy code with a minority already isolated and
# little spec-proven rebuild.
D={(0.64, 0.12, 0.24)}

# E: mild habit toward rebuilding once vulnerabilities are exposed.
E={(0.34, 0.34, 0.32)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=exposure, o[1]=containment, o[2]=proof, and s[0]=vulnerable legacy,
# s[1]=spec-proven rebuild, s[2]=isolated legacy infrastructure.
# Prediction: q(s') = B[u] q(s) for u in {patch, rebuild from spec, design isolation};
# q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of the noisy security readout):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about posture s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Isolation is pragmatic from s[0], rebuilding is pragmatic
# from s[2], patching is pragmatic maintenance in s[1], and IG rewards actions that resolve
# whether the component is exposed, proven, or un-upgradable critical infrastructure.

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

Specification-First Software Rebuild v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M25 (Dan Boneh, Ittai Abraham: "The models that broke our software will rebuild it").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
