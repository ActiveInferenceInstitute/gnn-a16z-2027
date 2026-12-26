# GNN Model: Verifiable Cross-Enterprise Delegation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A categorical Active Inference model of Christian Crowley's verifiable cross-enterprise delegation idea, in which the decision maker is the receiving enterprise's authorization gate enforcing customer-granted policy on an inbound cross-enterprise agent request. Hidden state s[0] is invalid or revoked authority, s[1] is ambiguous or partial authority, and s[2] is verifiably authorized within preapproved limits; observations o[0] are verification failure, o[1] is a partial or ambiguous credential, and o[2] is valid delegation. Actions u[0] deny or require manual approval, u[1] challenge the provider or issuer and request fresh signed proof, and u[2] verify signed delegation and enforce limits. The observation model makes most revoked credentials fail verification (o[0] 0.70 in s0) while a stale or out-of-scope credential can still look superficially valid when revocation is not queried (o[2] 0.20), and valid authority still suffers false failures (o[0] 0.20 in s2) and partial reads (o[1] 0.16), so the gate cannot trust a single superficial check across company boundaries. The log-preference vector C = (-2.6, -0.2, 2.5) strongly prefers valid delegation over partial credentials and penalizes verification failure, the prior D = (0.66, 0.21, 0.13) starts mostly invalid or revoked with residual ambiguity and verification chance, and the habit prior E = (0.50, 0.28, 0.22) favors familiar manual denial/approval over cryptographic automation; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=verification failure: signature, scope, expiry, or revocation check fails, o[1]=partial or ambiguous credential: some authority evidence but incomplete scope or delegation chain, o[2]=valid delegation: authority, limits, and current validity verified across organizations
D[3,1,type=float]       # Prior over initial hidden states: s[0]=invalid or revoked authority: absent, out of scope, expired, or revoked credential, s[1]=ambiguous or partial authority across company boundaries, s[2]=verifiably authorized within preapproved limits
E[3,type=float]         # Habit prior over actions: u[0]=deny the action or require manual human approval (safe containment, slow queue), u[1]=challenge the provider or issuer and request fresh signed proof, u[2]=verify signed delegation against shared permission records and enforce limits automatically
s[3,1,type=float]       # Current hidden-state belief over s[0]=invalid or revoked authority: absent, out of scope, expired, or revoked credential, s[1]=ambiguous or partial authority across company boundaries, s[2]=verifiably authorized within preapproved limits
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=verification failure: signature, scope, expiry, or revocation check fails, o[1]=partial or ambiguous credential: some authority evidence but incomplete scope or delegation chain, o[2]=valid delegation: authority, limits, and current validity verified across organizations
u[1,type=int]           # Chosen action index: u[0]=deny the action or require manual human approval (safe containment, slow queue), u[1]=challenge the provider or issuer and request fresh signed proof, u[2]=verify signed delegation against shared permission records and enforce limits automatically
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
# Most revoked or out-of-scope credentials fail verification (o[0] 0.70 in s0), but a stale
# credential can still look superficially valid when revocation is not queried (o[2] 0.20 in s0).
# Valid authority suffers false failures from clock skew or format mismatch (o[0] 0.20 in s2) and
# partial reads (o[1] 0.16). Partial credentials dominate ambiguous s1 (o[1] 0.58) while cached
# cross-company attestations make ambiguous authority look valid (o[2] 0.24 in s1).
A={
  (0.70, 0.18, 0.20),
  (0.10, 0.58, 0.16),
  (0.20, 0.24, 0.64)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority, s[2]=verifiably authorized within limits.
# u[0] deny or require manual approval: manual review confirms many invalid requests (s0 0.46),
#   can surface a fixable partial chain from s0 (s1 0.42, s2 0.12), resolves ambiguity slowly from s1
#   (s2 0.42, s1 0.46), but stalls verified authority from s2 and lets credentials expire (s2 0.28).
# u[1] challenge and request fresh signed proof: mostly confirms invalid authority from s0 (s0 0.78),
#   is the strongest resolution from ambiguous s1 to verified s2 (0.64), and adds latency when
#   re-challenging valid s2 (s2 0.54, s1 0.34).
# u[2] verify signed delegation and enforce limits: rejects invalid requests from s0 (s0 0.90),
#   resolves partial automated checks from s1 only partially (s2 0.44, s1 0.42), and best maintains
#   verified authority at s2 (s2 0.64) with revocation and expiry drift.
B={
  ( (0.46, 0.12, 0.26),
    (0.42, 0.46, 0.46),
    (0.12, 0.42, 0.28) ),
  ( (0.78, 0.08, 0.12),
    (0.18, 0.28, 0.34),
    (0.04, 0.64, 0.54) ),
  ( (0.90, 0.14, 0.12),
    (0.07, 0.42, 0.24),
    (0.03, 0.44, 0.64) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-2.60, -0.20, 2.50)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.66, 0.21, 0.13)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.50, 0.28, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=verification failure: signature, scope, expiry, or revocation check fails, o[1]=partial or ambiguous credential: some authority evidence but incomplete scope or delegation chain,
# o[2]=valid delegation: authority, limits, and current validity verified across organizations; s[0]=invalid or revoked authority: absent, out of scope, expired, or revoked credential,
# s[1]=ambiguous or partial authority across company boundaries, s[2]=verifiably authorized within preapproved limits.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=deny the action or require manual human approval (safe containment, slow queue),
# u[1]=challenge the provider or issuer and request fresh signed proof, u[2]=verify signed delegation against shared permission records and enforce limits automatically.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.60 q(o0 | u) + -0.20 q(o1 | u) + 2.50 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.50, 0.28, 0.22)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: denial/manual review u[0] is the safe containment route from invalid authority s[0];
# fresh-proof challenge u[1] resolves ambiguous s[1] into verified s[2]; automated verification u[2]
# sustains verified delegation at s[2] without human delay but stalls on partial credentials.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M10.json and the manuscript table.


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

Verifiable Cross-Enterprise Delegation v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M10 (Christian Crowley, Frontier: "Unlocking multi-enterprise agents").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
