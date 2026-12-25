# GNN Model: Lab-to-Media Distribution Funnel

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Lab-to-Media Distribution Funnel

## ModelAnnotation

A compact categorical Active Inference model of the research-media-as-access proposal in "Research media as access". The decision maker is a research-media editor or platform lead choosing whether to pitch a lab directly (u0), extend the originals format to package the lab's research (u1), or collaborate with MTS to sustain distribution (u2). Hidden states s[0..2] track whether a lab's research is unmediated (s0), has access in progress (s1), or has realized distribution access (s2); these states are not directly observed, so the editor must infer them from noisy demand signals o[0..2]: weak demand (o0), early engagement (o1), and strong proof (o2). Preference C favors o2 over o1 over o0, and prior D starts with most mass on unmediated research. The matrices are designed so action suitability is state-contingent: a direct pitch is best from s0, originals-format packaging from s1, and MTS collaboration from s2, while information gain rewards actions that resolve which funnel stage the lab is actually in. The resulting adaptive policy should pitch, then package, then sustain with MTS, falling back to earlier actions when access drifts. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: action u[0..2], next state, previous state
C[3,type=float]         # Log-preference vector over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof
u[1,type=int]           # Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS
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

# State semantics: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized.
# Observation semantics (rows of A and entries of C): o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof.
# Action semantics (slices of B and entries of E): u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS.

# A[o, s] = P(o | s); rows are observations o[0..2], columns are hidden states s[0..2],
# and every column sums to 1. The demand readout is noisy: each stage usually emits
# its matching demand signal but can be confused with the neighboring stage.
A={
  (0.78, 0.14, 0.08),
  (0.14, 0.70, 0.16),
  (0.08, 0.16, 0.76)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Each action is stage-matched: pitching (u0) advances unmediated
# labs into access in progress; originals packaging (u1) advances engaged labs to realized
# distribution; MTS collaboration (u2) best sustains realized distribution. Off-stage
# actions are mostly ineffective, and realized access can drift back to access in progress.
B={
  ( (0.47, 0.05, 0.04),
    (0.48, 0.85, 0.31),
    (0.05, 0.10, 0.65) ),
  ( (0.65, 0.04, 0.03),
    (0.30, 0.44, 0.42),
    (0.05, 0.52, 0.55) ),
  ( (0.70, 0.05, 0.03),
    (0.25, 0.68, 0.15),
    (0.05, 0.27, 0.82) )
}

# C: log-preferences over observations o[0..2]; ordering is weak demand < early engagement < strong proof.
C={(-2.1, 0.4, 1.7)}

# D: prior over initial hidden states s[0..2]; most mass on unmediated research that needs a platform.
D={(0.65, 0.25, 0.10)}

# E: mild habit prior over actions u[0..2]; slightly favors direct pitches and originals packaging.
E={(0.35, 0.35, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=unmediated, s[1]=in progress, s[2]=realized access to
# o[0]=weak demand, o[1]=early engagement, o[2]=strong proof, and B[u,s',s] = P(s_next | s_prev, u)
# for u[0]=direct pitch, u[1]=originals extension, u[2]=MTS collaboration.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) ∝ exp( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Pragmatic value (expected utility over demand observations):
#   EU(u) = sum_o q(o | u) C[o], with C ordering o[2] > o[1] > o[0].
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16:
#   q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) / sum_v E[v] exp(gamma * neg-EFE(v)).
# Reading: EU pulls the editor toward realized distribution access (s2, o2), while IG makes
# probing actions attractive when the lab's funnel stage is uncertain, so the selected policy
# should pitch directly when s0 is believed, extend originals when s1 is believed, and use MTS
# when s2 is believed, switching when demand signals move the belief.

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

Lab-to-Media Distribution Funnel v2 - refined Active Inference GNN representation of a16z Big Ideas 2027 idea M43 (Steven Xiao: "Research media as access").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
