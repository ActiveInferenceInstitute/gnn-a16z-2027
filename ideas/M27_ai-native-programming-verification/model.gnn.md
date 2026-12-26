## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Spec-Led Verification Workflow

## ModelAnnotation
This illustrative factored categorical POMDP formalizes the AI-native verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". A software team lead chooses reuse_prove_fragments (u0), generate_impl_proof (u1), or author_gatekeep_spec (u2) over two state factors: s_artifact (unverified_ai_code, checked_implementation, reviewed_spec) and s_grounding (4 levels generated_gap, generated_sound, reused_gap, reused_sound folding code provenance and spec quality). Observations report o_verification_signal (bug_or_spec_gap, proof_check_pass, spec_adopted) and o_spec_clarity (ambiguous_intent, precise_spec), with C_verification_signal = (-4.0, 0.2, 3.6) and C_spec_clarity = (-1.0, 1.0). Generation moves unverified code to checked (0.74) but churns checked implementations (0.34 to unverified), reuse consolidates checked code (0.60) and extracts specs (0.28) while over-reuse erodes reviewed specs (0.30 to unverified), and spec authoring sustains reviewed specs (0.66) but risks drift from unverified code (0.56 stays) and heuristic specs. Priors D_artifact = (0.62, 0.24, 0.14), D_grounding = (0.352, 0.198, 0.288, 0.162), and E = (0.26, 0.50, 0.24) start near unverified generated code with an AI-generation reflex; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_artifact[3,1,type=float]
s_grounding[4,1,type=float]
o_verification_signal[3,1,type=int]
o_spec_clarity[2,1,type=int]
u[3,1,type=int]
A_verification_signal[3,3,4,type=float]
A_spec_clarity[2,3,4,type=float]
B_artifact[3,3,3,type=float]
B_grounding[3,4,4,type=float]
C_verification_signal[3,type=float]
C_spec_clarity[2,type=float]
D_artifact[3,type=float]
D_grounding[4,type=float]
E[3,type=float]

## Connections
D_artifact>s_artifact
D_grounding>s_grounding
(s_artifact,u)>B_artifact
(s_grounding,u)>B_grounding
(s_artifact,s_grounding)>A_verification_signal
A_verification_signal>o_verification_signal
C_verification_signal>o_verification_signal
(s_artifact,s_grounding)>A_spec_clarity
A_spec_clarity>o_spec_clarity
C_spec_clarity>o_spec_clarity
B_artifact>s_artifact
B_grounding>s_grounding

## InitialParameterization
# A_verification_signal[o_verification_signal | s_artifact, s_grounding]:
# outcomes (bug_or_spec_gap, proof_check_pass, spec_adopted); conditional
# probabilities sum to 1 over the 3x4 state grid. Unverified code reads bugs
# 0.86 in generated_gap (0.82 reused_gap) with shallow proof passes 0.08-0.12;
# checked code reads proof 0.76-0.78 when sound but 0.68-0.72 when gap;
# reviewed spec reads spec_adopted 0.48 gap / 0.56-0.57 sound with proof
# traffic 0.30-0.36. A_spec_clarity[o_spec_clarity | s_artifact, s_grounding]:
# outcomes (ambiguous_intent, precise_spec). Gap states read ambiguous mostly
# (0.68-0.86) though reviewed_spec with a gap still looks precise 0.32 -- a
# false-confidence confusion; sound states read precise 0.40-0.92 rising with
# artifact review.
A_verification_signal={
 ((0.86,0.76,0.82,0.72),(0.24,0.14,0.2,0.12),(0.22,0.08,0.2,0.07)),
 ((0.08,0.16,0.12,0.2),(0.68,0.76,0.72,0.78),(0.3,0.36,0.32,0.36)),
 ((0.06,0.08,0.06,0.08),(0.08,0.1,0.08,0.1),(0.48,0.56,0.48,0.57))
}
A_spec_clarity={
 ((0.86,0.6,0.86,0.6),(0.78,0.24,0.78,0.24),(0.68,0.08,0.68,0.08)),
 ((0.14,0.4,0.14,0.4),(0.22,0.76,0.22,0.76),(0.32,0.92,0.32,0.92))
}
# s_artifact controlled by u (columns are previous states, rows next states):
#   u0: from unverified_ai_code -> unverified_ai_code:0.54, checked_implementation:0.36, reviewed_spec:0.10; from checked_implementation -> unverified_ai_code:0.12, checked_implementation:0.60, reviewed_spec:0.28; from reviewed_spec -> unverified_ai_code:0.30, checked_implementation:0.46, reviewed_spec:0.24
#   u1: from unverified_ai_code -> unverified_ai_code:0.16, checked_implementation:0.76, reviewed_spec:0.08; from checked_implementation -> unverified_ai_code:0.36, checked_implementation:0.44, reviewed_spec:0.20; from reviewed_spec -> unverified_ai_code:0.08, checked_implementation:0.44, reviewed_spec:0.48
#   u2: from unverified_ai_code -> unverified_ai_code:0.61, checked_implementation:0.16, reviewed_spec:0.23; from checked_implementation -> unverified_ai_code:0.37, checked_implementation:0.34, reviewed_spec:0.29; from reviewed_spec -> unverified_ai_code:0.15, checked_implementation:0.31, reviewed_spec:0.54
# s_grounding controlled by u (columns are previous states, rows next states):
#   u0: from generated_gap -> generated_gap:0.22, generated_sound:0.08, reused_gap:0.50, reused_sound:0.20; from generated_sound -> generated_gap:0.10, generated_sound:0.20, reused_gap:0.24, reused_sound:0.46; from reused_gap -> generated_gap:0.12, generated_sound:0.04, reused_gap:0.60, reused_sound:0.24; from reused_sound -> generated_gap:0.05, generated_sound:0.11, reused_gap:0.29, reused_sound:0.55
#   u1: from generated_gap -> generated_gap:0.55, generated_sound:0.31, reused_gap:0.09, reused_sound:0.05; from generated_sound -> generated_gap:0.24, generated_sound:0.62, reused_gap:0.04, reused_sound:0.10; from reused_gap -> generated_gap:0.46, generated_sound:0.26, reused_gap:0.18, reused_sound:0.10; from reused_sound -> generated_gap:0.20, generated_sound:0.52, reused_gap:0.08, reused_sound:0.20
#   u2: from generated_gap -> generated_gap:0.39, generated_sound:0.35, reused_gap:0.14, reused_sound:0.12; from generated_sound -> generated_gap:0.15, generated_sound:0.59, reused_gap:0.05, reused_sound:0.21; from reused_gap -> generated_gap:0.36, generated_sound:0.32, reused_gap:0.17, reused_sound:0.15; from reused_sound -> generated_gap:0.14, generated_sound:0.54, reused_gap:0.06, reused_sound:0.26
B_artifact={
 ((0.54,0.12,0.3),(0.36,0.6,0.46),(0.1,0.28,0.24)),
 ((0.16,0.36,0.08),(0.76,0.44,0.44),(0.08,0.2,0.48)),
 ((0.61,0.37,0.15),(0.16,0.34,0.31),(0.23,0.29,0.54))
}
B_grounding={
 ((0.22,0.1,0.12,0.05),(0.08,0.2,0.04,0.11),(0.5,0.24,0.6,0.29),(0.2,0.46,0.24,0.55)),
 ((0.55,0.24,0.46,0.2),(0.31,0.62,0.26,0.52),(0.09,0.04,0.18,0.08),(0.05,0.1,0.1,0.2)),
 ((0.39,0.15,0.36,0.14),(0.35,0.59,0.32,0.54),(0.14,0.05,0.17,0.06),(0.12,0.21,0.15,0.26))
}
# C_verification_signal = (-4.0, 0.2, 3.6) for (bug_or_spec_gap,
# proof_check_pass, spec_adopted); C_spec_clarity = (-1.0, 1.0) for
# (ambiguous_intent, precise_spec); joint preference sums modalities.
C_verification_signal={(-4,0.2,3.6)}
C_spec_clarity={(-1,1)}
# D_artifact = (0.62, 0.24, 0.14); D_grounding = (0.352, 0.198, 0.288, 0.162)
# (provenance fresh 0.55 / reused 0.45 cross spec gap 0.64 / sound 0.36).
D_artifact={(0.62,0.24,0.14)}
D_grounding={(0.35,0.2,0.29,0.16)}
# E = (0.26, 0.50, 0.24) for (reuse, generate+proof, author/gatekeep spec).
E={(0.26,0.5,0.24)}

## Equations
# Factored categorical POMDP over state factors s_artifact (size 3: unverified_ai_code, checked_implementation, reviewed_spec), s_grounding (size 4: generated_gap, generated_sound, reused_gap, reused_sound)
# and observation modalities o_verification_signal (size 3: bug_or_spec_gap, proof_check_pass, spec_adopted), o_spec_clarity (size 2: ambiguous_intent, precise_spec).
# P(o_verification_signal, o_spec_clarity | s_artifact, s_grounding) = product over modalities of A_<mod>[outcome | all factors].
# P(s_artifact_prime, s_grounding_prime | s_artifact, s_grounding, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_verification_signal[o_verification_signal] + C_spec_clarity[o_spec_clarity].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: generation-plus-proof is the fast route out of unverified code but
# churns checked implementations; reuse-and-prove fragments consolidates checked
# code and extracts reusable interfaces while over-reuse erodes reviewed specs;
# spec authoring and human gatekeeping sustain reviewed specs, improve spec
# quality, and are risky when grounded in unverified code.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M27.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=10

## ActInfOntologyAnnotation
s_artifact=HiddenStateFactor0
s_grounding=HiddenStateFactor1
o_verification_signal=ObservationModality0
o_spec_clarity=ObservationModality1
u=Action
A_verification_signal=LikelihoodMatrixModality0
A_spec_clarity=LikelihoodMatrixModality1
B_artifact=TransitionMatrixFactor0
B_grounding=TransitionMatrixFactor1
C_verification_signal=PreferenceModality0
C_spec_clarity=PreferenceModality1
D_artifact=PriorFactor0
D_grounding=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_artifact: action_next_state_previous_state
b_tensor_order_grounding: action_next_state_previous_state
num_timesteps: 10
gamma: 16.0

## Footer
Spec-Led Verification Workflow v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M27 (Joachim Neu: "AI-native programming changes how we design and verify software (but leave more room for human programmers)").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
