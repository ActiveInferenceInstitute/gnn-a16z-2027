# GNN Model: Verifiable Cross-Enterprise Delegation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A compact categorical Active Inference model of the verifiable-delegation thesis in "Unlocking multi-enterprise agents", in which the decision maker is the receiving enterprise's authorization gate enforcing customer-granted policy on an inbound cross-enterprise agent action request. Hidden state s[0] is invalid or revoked authority, s[1] is ambiguous or partial authority, and s[2] is verifiably authorized within preapproved limits; observations o[0] are verification failure, o[1] is a partial or ambiguous credential, and o[2] is valid delegation. Actions u[0] deny or require manual approval, u[1] challenge the provider or issuer and request fresh signed proof, and u[2] verify signed delegation and enforce limits. The preference vector C = (-2.5, -0.2, 2.6) orders o[2] > o[1] > o[0], and the prior D = (0.56, 0.29, 0.15) starts with most mass on invalid or ambiguous authority because identity systems were built for one organization. Because the gate does not see authority directly—only noisy verification outcomes and partial credential evidence—it must infer whether authority is valid, ambiguous, or stale before acting. In these illustrative transitions denial/manual review is pragmatically favored from invalid s[0], a fresh-proof challenge from ambiguous s[1], and cryptographic verification from verified s[2], while expiry and revocation keep valid authority drifting back toward ambiguity; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation
D[3,1,type=float]       # Prior over initial hidden states: s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority, s[2]=verifiably authorized within limits
E[3,type=float]         # Habit prior over actions: u[0]=deny or require manual approval, u[1]=challenge and request fresh signed proof, u[2]=verify signed delegation and enforce limits
s[3,1,type=float]       # Current hidden-state belief over s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized within preapproved limits
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=invalid/revoked, s'[1]=ambiguous/partial, s'[2]=verifiably authorized within preapproved limits
o[3,1,type=int]         # Observation: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation
u[1,type=int]           # Chosen action index: u[0]=deny or require manual approval, u[1]=challenge and request fresh signed proof, u[2]=verify signed delegation and enforce limits
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation.
# Signature and scope checks are highly diagnostic at the extremes; partial credentials
# are the least certain observation and can appear for both ambiguous and valid states.
A={
  (0.88, 0.19, 0.03),
  (0.09, 0.68, 0.09),
  (0.03, 0.13, 0.88)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority, s[2]=verifiably authorized within limits.
# Action 0 = u[0] deny or require manual approval: manual review resolves invalid/ambiguous
#   authority toward a fuller credential (0.46 from s[0] and s[1] to s[1]), but stalls or
#   lets credentials expire from s[2] (0.38 to s[1], 0.30 to s[0]).
# Action 1 = u[1] challenge and request fresh signed proof: mostly stays invalid from s[0]
#   (0.68), is the strongest s[1]->s[2] resolution path (0.60 from s[1]), and disturbs s[2].
# Action 2 = u[2] verify signed delegation and enforce limits: verification fails on invalid s[0]
#   (0.80 stays s[0]), gives partial progress from s[1] (0.44 to s[2]), and is strongest at
#   maintaining verified s[2] (0.46) with expiry/revocation drift.
B={
  ( (0.46, 0.22, 0.30),
    (0.46, 0.46, 0.38),
    (0.08, 0.32, 0.32) ),
  ( (0.68, 0.10, 0.22),
    (0.26, 0.30, 0.42),
    (0.06, 0.60, 0.36) ),
  ( (0.80, 0.14, 0.22),
    (0.16, 0.42, 0.32),
    (0.04, 0.44, 0.46) )
}

# C: log preferences that favor valid verifiable delegation: o[0] < o[1] < o[2].
C={(-2.5, -0.2, 2.6)}

# D: start mostly with invalid or ambiguous authority, with residual chance of valid delegation.
D={(0.56, 0.29, 0.15)}

# E: habit prior tilts toward denying or escalating to manual approval, with meaningful challenge/verify weight.
E={(0.42, 0.30, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=verification failure, o[1]=partial or ambiguous credential,
# o[2]=valid delegation, and s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority,
# s[2]=verifiably authorized within limits; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=deny or require manual approval, u[1]=challenge and request fresh signed proof,
# u[2]=verify signed delegation and enforce limits.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.5 q(o0 | u) - 0.2 q(o1 | u) + 2.6 q(o2 | u),
#   which rewards actions whose predicted observations approach o[2]=valid delegation.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.56, 0.29, 0.15) with E=(0.42, 0.30, 0.28):
#   u0: EU=-0.499, IG=0.455, neg-EFE=-0.044, q(pi=u0)=0.212
#   u1: EU=-0.454, IG=0.512, neg-EFE=+0.058, q(pi=u1)=0.779
#   u2: EU=-0.706, IG=0.489, neg-EFE=-0.218, q(pi=u2)=0.009
# Model-specific reading: at pure s[0] denial/manual review u[0] has the best EU (-0.93 vs -1.39
# and -1.67); at s[1] the fresh-proof challenge u[1] has the best EU (+1.02 vs +0.55 for u[2]);
# at s[2] verification u[2] has the best EU (+0.45). Over the 21x21 simplex the pragmatic regions are
# 45/142/44 grid beliefs; u[0] has the highest IG at the three pure states, but u[2] is IG-maximal on
# most grid beliefs (125/231, with u1 on 73 and u0 on 33) and mean IG is nearly equal (0.471/0.492/0.491).
# The policy is therefore pragmatic: a fresh-proof challenge is selected from ambiguous authority
# because of its high EU, not because alternative responses produce no resolving evidence.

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

Verifiable Cross-Enterprise Delegation v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M10 (Christian Crowley, Frontier: "Unlocking multi-enterprise agents").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
