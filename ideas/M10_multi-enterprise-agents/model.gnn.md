## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A factored categorical Active Inference model of Christian Crowley's verifiable cross-enterprise delegation thesis, in which the receiving enterprise's authorization gate enforces customer-granted policy on an inbound provider-agent request. State factor s_authority distinguishes revoked, ambiguous, and verified authority while s_revocation distinguishes stale_record from fresh_revocation_record, because revocation lag can make invalid authority look valid and valid authority look failed. Modalities o_credential (verification_fail, partial_credential, valid_delegation) and o_record (revocation_unclear, revocation_clear) report noisy cross-company evidence across all state combinations; stale revoked credentials can appear valid (0.26) and valid credentials can false-fail under stale records. Actions are u[0] Deny or manual approval, u[1] Challenge fresh proof, u[2] Verify and enforce, and u[3] Refresh revocation registry. Log-preferences C_credential = (-2.6, -0.2, 2.5) and C_record = (-0.5, 0.35) reward valid delegation and clear revocation while penalizing failures, with priors D_authority = (0.62, 0.24, 0.14), D_revocation = (0.74, 0.26), and habit E = (0.46, 0.26, 0.18, 0.10) favoring manual containment; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_authority[3,1,type=float]
s_revocation[2,1,type=float]
o_credential[3,1,type=int]
o_record[2,1,type=int]
u[4,1,type=int]
A_credential[3,3,2,type=float]
A_record[2,3,2,type=float]
B_authority[4,3,3,type=float]
B_revocation[4,2,2,type=float]
C_credential[3,type=float]
C_record[2,type=float]
D_authority[3,type=float]
D_revocation[2,type=float]
E[4,type=float]

## Connections

D_authority>s_authority
(s_authority,u)>B_authority
B_authority>s_authority
D_revocation>s_revocation
(s_revocation,u)>B_revocation
B_revocation>s_revocation
(s_authority,s_revocation)>A_credential
A_credential>o_credential
C_credential>o_credential
(s_authority,s_revocation)>A_record
A_record>o_record
C_record>o_record

## InitialParameterization

# A_credential[outcome, s_authority, s_revocation]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Outcomes distinguish verified authority with fresh records (valid_delegation 0.78) from verified authority under stale records (0.58), while revoked stale credentials falsely look valid 0.26 and fail only 0.62; ambiguous authority yields partial credentials 0.54-0.62 with 0.14-0.68 valid-delegation leakage.
A_credential={
 ((0.620, 0.840), (0.180, 0.240), (0.260, 0.100)),
 ((0.120, 0.100), (0.540, 0.620), (0.160, 0.120)),
 ((0.260, 0.060), (0.280, 0.140), (0.580, 0.780))
}

# A_record[outcome, s_authority, s_revocation]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Revocation clarity depends strongly on freshness (revoked fresh 0.94 clear vs stale 0.28; verified fresh 0.92 vs stale 0.34), but stale records remain noisy and unclear even for verified authority (0.66), so the record modality alone cannot certify authority.
A_record={
 ((0.720, 0.060), (0.780, 0.140), (0.660, 0.080)),
 ((0.280, 0.940), (0.220, 0.860), (0.340, 0.920))
}

# B_authority[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: revoked, ambiguous, verified.
# Domain reading: Deny/manual approval contains invalid requests (revoked stays revoked 0.56) and resolves ambiguity slowly (ambiguous->verified 0.44) but stalls verified work (verified->ambiguous 0.50); challenge resolves ambiguous->verified 0.68; automated verification maintains verified 0.72 but only partially resolves ambiguity (0.46); refreshing the registry clarifies ambiguous (0.48) while never laundering revoked authority (revoked stays revoked 0.78).
B_authority={
 ((0.560, 0.120, 0.160),(0.340, 0.440, 0.500),(0.100, 0.440, 0.340)),
 ((0.820, 0.060, 0.080),(0.140, 0.260, 0.380),(0.040, 0.680, 0.540)),
 ((0.900, 0.080, 0.060),(0.080, 0.460, 0.220),(0.020, 0.460, 0.720)),
 ((0.780, 0.100, 0.060),(0.160, 0.420, 0.160),(0.060, 0.480, 0.780))
}

# B_revocation[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: stale_record, fresh_revocation_record.
# Domain reading: Refresh registry is the direct freshness lever (stale->fresh 0.82), challenge pulls fresh records moderately (0.62), manual review weakly (0.38), and automated verification alone mostly depends on existing freshness (stale->fresh 0.30), creating a deliberate side-effect and dependency between gate actions.
B_revocation={
 ((0.620, 0.240),(0.380, 0.760)),
 ((0.380, 0.160),(0.620, 0.840)),
 ((0.700, 0.140),(0.300, 0.860)),
 ((0.180, 0.060),(0.820, 0.940))
}

# C_credential[outcome] log-preferences over verification_fail, partial_credential, valid_delegation.
C_credential={(-2.600, -0.200, 2.500)}

# C_record[outcome] log-preferences over revocation_unclear, revocation_clear.
C_record={(-0.500, 0.350)}

# D_authority[state] prior over revoked, ambiguous, verified.
D_authority={(0.620, 0.240, 0.140)}

# D_revocation[state] prior over stale_record, fresh_revocation_record.
D_revocation={(0.740, 0.260)}

# E[action] habit prior over Deny or manual approval, Challenge fresh proof, Verify and enforce, Refresh revocation registry.
E={(0.460, 0.260, 0.180, 0.100)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_authority, s_revocation) and joint observation o = (o_credential, o_record).
# Generative factorization: P(o | s) = A_credential[o_credential | s_authority,s_revocation] * A_record[o_record | s_authority,s_revocation].
# Action-conditioned transitions: P(s' | s, u) = B_authority[s_authority' | s_authority, u] * B_revocation[s_revocation' | s_revocation, u].
# Observation log-preference (additive across modalities): C(o) = C_credential[o_credential] + C_record[o_record], with C_credential = {(-2.600, -0.200, 2.500)}; C_record = {(-0.500, 0.350)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.260, 0.180, 0.100)} and gamma = 16.
# Mechanism: u[0] manual approval and u[2] automated enforcement act on s_authority with different speed/containment profiles, u[1] challenge pulls fresh proof across both factors, and u[3] refresh directly repairs s_revocation so later checks are more informative.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M10.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_authority=HiddenStateFactor0
s_revocation=HiddenStateFactor1
o_credential=ObservationModality0
o_record=ObservationModality1
u=Action
A_credential=LikelihoodMatrixModality0
A_record=LikelihoodMatrixModality1
B_authority=TransitionMatrixFactor0
B_revocation=TransitionMatrixFactor1
C_credential=PreferenceModality0
C_record=PreferenceModality1
D_authority=PriorFactor0
D_revocation=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_authority: action_next_state_previous_state
b_tensor_order_revocation: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Verifiable Cross-Enterprise Delegation v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M10; illustrative model, not an empirical forecast.

## Signature

pending
