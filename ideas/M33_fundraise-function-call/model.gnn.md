## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Permissioned Seed-Round Matching

## ModelAnnotation
An illustrative factored categorical POMDP of the function-call fundraise in “The fundraise becomes a function call”, where a seed-stage founder chooses manual list and close work (u0), the private verified permissioned call (u1), or public listing for sale (u2). State factor s_round tracks round stage (Unmatched/invisible, Permissioned match staging, Cleared terms/bidders) and s_verification tracks data verification depth (Unverified profile, System-verified data), giving six joint states. Observation modalities separate delayed market response o_market (silence, qualified engagement, terms and bidders) from evidence provenance o_evidence (proxy/résumé claims vs connected-system verification), giving six joint observations. C_market=(-2.2, 0.7, 2.1), C_evidence=(-0.9, 0.9), D_round=(0.72, 0.19, 0.09), D_verification=(0.78, 0.22), and E=(0.60, 0.28, 0.12) encode stakes, starting point, and habit. Privacy makes staging look silent, manual close and permissioned staging both need a signer, and public listing leaks and erodes stage and verification; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock
s_round[3,1,type=float]
s_verification[2,1,type=float]
o_market[3,1,type=int]
o_evidence[2,1,type=int]
u[3,1,type=int]
A_market[3,3,2,type=float]
A_evidence[2,3,2,type=float]
B_round[3,3,3,type=float]
B_verification[3,2,2,type=float]
C_market[3,type=float]
C_evidence[2,type=float]
D_round[3,type=float]
D_verification[2,type=float]
E[3,type=float]

## Connections
D_round>s_round
D_verification>s_verification
(s_round,u)>B_round
(s_verification,u)>B_verification
(s_round,s_verification)>A_market
A_market>o_market
C_market>o_market
(s_round,s_verification)>A_evidence
A_evidence>o_evidence
C_evidence>o_evidence
B_round>s_round
B_verification>s_verification

## InitialParameterization
# A_market[market_response, s_round, s_verification]: outcome distributions over [silence, engagement, terms] sum to 1 for each (round, verification) pair. Unmatched+unverified is mostly silence 0.68; staging+verified reads silence 0.22 and engagement 0.66 with only 0.12 terms; cleared+verified reads terms and bidders 0.78.
# A_evidence[evidence_provenance, s_round, s_verification]: sums to 1 over [proxy claims, connected verification]. Unverified states read proxy claims 0.88 (unmatched), 0.84 (staging), 0.70 (cleared); verified states read connected verification 0.90, 0.92, 0.96.

A_market={
 ((0.68,0.58),(0.42,0.22),(0.10,0.04)),
 ((0.26,0.34),(0.48,0.66),(0.30,0.18)),
 ((0.06,0.08),(0.10,0.12),(0.60,0.78))
}

A_evidence={
 ((0.88,0.10),(0.84,0.08),(0.70,0.04)),
 ((0.12,0.90),(0.16,0.92),(0.30,0.96))
}

# B_round[u, next_round, previous_round]: action slices u0 manual, u1 permissioned call, u2 public listing; previous-state columns sum to 1. u0 is slow from unmatched (0.48 unmatched, 0.40 staging) but sustains cleared terms 0.64; u1 moves unmatched→staging 0.60 and staging→cleared 0.52, and from cleared renews staging 0.40/unmatched 0.22; u2 leaks staging→unmatched 0.48 and cleared→unmatched 0.30.
# B_verification[u, next_verification, previous_verification]: 2x2 per action, columns sum to 1. u0 retains verified 0.74; u1 converts unverified→verified 0.72 and retains verified 0.88; u2 degrades verified→unverified 0.42 and keeps unverified at 0.86.

B_round={
 ((0.48,0.08,0.06),(0.40,0.40,0.30),(0.12,0.52,0.64)),
 ((0.24,0.08,0.22),(0.60,0.40,0.40),(0.16,0.52,0.38)),
 ((0.38,0.48,0.30),(0.36,0.34,0.46),(0.26,0.18,0.24))
}

B_verification={
 ((0.80,0.26),(0.20,0.74)),
 ((0.28,0.12),(0.72,0.88)),
 ((0.86,0.42),(0.14,0.58))
}

# C_market=(−2.2, 0.7, 2.1); C_evidence=(−0.9, 0.9). Joint preference sums modalities.

C_market={(-2.20, 0.70, 2.10)}

C_evidence={(-0.90, 0.90)}

# D_round=(0.72, 0.19, 0.09); D_verification=(0.78, 0.22).

D_round={(0.72, 0.19, 0.09)}

D_verification={(0.78, 0.22)}

# E=(0.60, 0.28, 0.12) over u0 manual, u1 permissioned call, u2 public listing.

E={(0.60, 0.28, 0.12)}

## Equations
# Factored categorical POMDP for Permissioned Seed-Round Matching:
# Joint hidden state s = (s_round, s_verification) with cardinalities 3 x 2 = 6;
# joint observation o = (o_market, o_evidence) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_market[o_market | s_round, s_verification] * A_evidence[o_evidence | s_round, s_verification]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_round[s_round' | s_round, u] * B_verification[s_verification' | s_verification, u]
# Preference sums across modalities:
#   C(o) = C_market[o_market] + C_evidence[o_evidence] = (-2.20,0.70,2.10)[market] + (-0.90,0.90)[evidence].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Manual list work (u0) is slow from unmatched (0.48 stays unmatched) but closes staging at 0.52 and sustains cleared terms at 0.64 through a person who signs; the permissioned call (u1) verifies unverified data (0.72), moves unmatched to staging (0.60) and staging to cleared (0.52), refreshes the next milestone from cleared (0.40 staging, 0.22 unmatched), and is invisible enough that staging often reads silent (A_market silence 0.22/0.42). Public listing (u2) broadcasts but leaks: staging to unmatched 0.48, cleared to unmatched 0.30, and verified data degrades to unverified 0.42. The o_evidence modality separates connected-system verification from proxy/résumé claims so stage and verification depth are inferred jointly.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M33.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_round=HiddenStateFactor0
s_verification=HiddenStateFactor1
o_market=ObservationModality0
o_evidence=ObservationModality1
u=Action
A_market=LikelihoodMatrixModality0
A_evidence=LikelihoodMatrixModality1
B_round=TransitionMatrixFactor0
B_verification=TransitionMatrixFactor1
C_market=PreferenceModality0
C_evidence=PreferenceModality1
D_round=PriorFactor0
D_verification=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_round: action_next_state_previous_state
b_tensor_order_verification: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Permissioned Seed-Round Matching v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M33 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
