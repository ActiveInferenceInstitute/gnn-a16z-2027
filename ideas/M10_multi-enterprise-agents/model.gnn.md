# GNN Model: Verifiable Cross-Enterprise Delegation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A compact categorical Active Inference model of the verifiable-delegation thesis in "Unlocking multi-enterprise agents", in which the decision maker is the receiving enterprise's authorization gate, enforcing customer-granted policy, deciding how to handle an inbound cross-enterprise agent action request. Hidden state s tracks the status of the presented authority: s[0] is invalid or revoked authority, s[1] is ambiguous or partial authority, and s[2] is verifiably authorized within limits. Observations o are noisy verification outcomes: o[0] is a verification failure, o[1] is a partial or ambiguous credential, and o[2] is valid delegation. Actions u are u[0] deny or require manual approval, u[1] accept self-reported authority, and u[2] verify the signed delegation chain and enforce limits. C prefers valid verifiable delegation (o[2] > o[1] > o[0]); D starts with substantial mass on invalid and ambiguous authority because existing identity systems were built for a single organization and break down across company boundaries. Because a provider's claim does not reveal whether the delegation chain is still valid and in scope, the gate must infer authority status from checks and adapt: deny or escalate invalid authority, verify partial credentials, and keep verifying and enforcing limits once authority is verified. Accepting self-reported authority is fast but leaves invalid or ambiguous authority unverified, so it is only a weak habitual pull. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=failure, o[1]=partial credential, o[2]=valid delegation
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation
u[1,type=int]           # u[0]=deny or manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits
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

# A: noisy readout of authority verification status; columns are P(o | s) and sum to 1.
# o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation.
A={
  (0.82, 0.14, 0.04),
  (0.13, 0.69, 0.11),
  (0.05, 0.17, 0.85)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = deny or require manual approval, u[1] = accept self-reported authority,
# u[2] = verify signed delegation and enforce limits.
B={
  ( (0.25, 0.20, 0.35),
    (0.65, 0.60, 0.35),
    (0.10, 0.20, 0.30) ),
  ( (0.72, 0.30, 0.32),
    (0.22, 0.55, 0.38),
    (0.06, 0.15, 0.30) ),
  ( (0.65, 0.06, 0.30),
    (0.30, 0.22, 0.15),
    (0.05, 0.72, 0.55) )
}

# C: log preferences that favor valid verifiable delegation: o[0] < o[1] < o[2].
C={(-2.3, -0.1, 2.5)}

# D: start with substantial mass on invalid and ambiguous authority.
D={(0.48, 0.34, 0.18)}

# E: habit prior tilts toward denying or escalating to manual approval.
E={(0.38, 0.28, 0.34)}

## Equations

# Model-specific generative model (M10):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=valid delegation.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Denial is optimal when authority appears
# invalid and triggers a documented resubmission, verification resolves partial
# authority into valid delegation, and verification sustains valid authority.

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

Verifiable Cross-Enterprise Delegation v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M10 (Christian Crowley, Frontier: "Unlocking multi-enterprise agents").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
