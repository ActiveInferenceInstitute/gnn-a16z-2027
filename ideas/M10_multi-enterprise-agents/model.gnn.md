# GNN Model: Verifiable Cross-Enterprise Delegation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A compact categorical Active Inference model of the verifiable-delegation thesis in "Unlocking multi-enterprise agents", in which the decision maker is the receiving enterprise's authorization gate, enforcing customer-granted policy, deciding how to handle an inbound cross-enterprise agent action request. Hidden state s[0] is invalid or revoked authority, s[1] is ambiguous or partial authority, and s[2] is verifiably authorized within limits; observations o[0] are verification failure, o[1] is a partial or ambiguous credential, and o[2] is valid delegation; actions u[0] deny or require manual approval, u[1] accept self-reported authority, and u[2] verify signed delegation and enforce limits. The preference vector C favors valid verifiable delegation o[2] > o[1] > o[0], and the prior D starts mostly with invalid or ambiguous authority because identity systems were built for one organization. Because the gate does not see authority directly—only noisy verification outcomes and partial credential evidence—it must infer whether authority is actually valid, ambiguous, or stale before acting. The redesigned transitions make action suitability belief-contingent: requiring proof or manual approval is favored when authority appears invalid, cryptographic verification is favored once a partial credential exists and maintains verified authority, while accepting self-reported authority leaves ambiguity unresolved and is never preferred. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation
D[3,1,type=float]       # Prior over initial hidden states: s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority, s[2]=verifiably authorized within limits
E[3,type=float]         # Habit prior over actions: u[0]=deny or require manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits
s[3,1,type=float]       # Current hidden-state belief over s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized within limits
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=invalid/revoked, s'[1]=ambiguous/partial, s'[2]=verifiably authorized within limits
o[3,1,type=int]         # Observation: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation
u[1,type=int]           # Chosen action index: u[0]=deny or require manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits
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

# A: noisy readout of authority verification status; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation.
A={
  (0.84, 0.12, 0.04),
  (0.12, 0.72, 0.12),
  (0.04, 0.16, 0.84)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority, s[2]=verifiably authorized within limits.
# Action 0 = u[0] deny or require manual approval: prompts proof from invalid authority s[0]->s[1], slow on s[1], blocks s[2].
# Action 1 = u[1] accept self-reported authority: leaves invalid/ambiguous claims largely unresolved, risks false acceptance.
# Action 2 = u[2] verify signed delegation and enforce limits: keeps invalid blocked, strongest s[1]->s[2], maintains s[2].
B={
  ( (0.42, 0.30, 0.08),
    (0.52, 0.55, 0.40),
    (0.06, 0.15, 0.52) ),
  ( (0.72, 0.12, 0.05),
    (0.23, 0.70, 0.25),
    (0.05, 0.18, 0.70) ),
  ( (0.88, 0.12, 0.04),
    (0.10, 0.36, 0.08),
    (0.02, 0.52, 0.88) )
}

# C: log preferences that favor valid verifiable delegation: o[0] < o[1] < o[2].
C={(-2.3, -0.2, 2.4)}

# D: start mostly with invalid or ambiguous authority, with residual chance of valid delegation.
D={(0.66, 0.22, 0.12)}

# E: habit prior tilts toward denying or escalating to manual approval.
E={(0.44, 0.30, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=verification failure, o[1]=partial or ambiguous credential,
# o[2]=valid delegation, and s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority,
# s[2]=verifiably authorized within limits; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=deny or require manual approval, u[1]=accept self-reported authority,
# u[2]=verify signed delegation and enforce limits.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards actions whose predicted observations approach o[2]=valid delegation.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards verification checks that distinguish valid from partial or stale authority.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: while belief favors s[0], denying/manual escalation u[0] beats self-report
# acceptance u[1] and keeps verification from being wasted; once s[1] is credible, verification u[2]
# is strongly preferred; once s[2] is credible, u[2] maintains verifiable authorization while u[0] blocks it.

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

Verifiable Cross-Enterprise Delegation v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M10 (Christian Crowley, Frontier: "Unlocking multi-enterprise agents").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
