## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Revision-History Talent Signal

## ModelAnnotation
An illustrative factored categorical POMDP of the revision-history thesis in “The hiring signal is in the edit history”, where a recruiter or hiring manager chooses finished-artifact judging (u0), a revision interview (u1), or centering revision history in hiring (u2). State factors separate process visibility s_process (Opaque polished artifact, Revision behavior observed, Verified intervention judgment) from explanation depth s_explanation (Surface rationale vs Tradeoff + disconfirming evidence), giving six joint states. Observation modalities separate process evidence o_evidence (finished product only, revision moves/rationale, confirmed intervention judgment) from rationale quality o_rationale (vague justification vs tradeoff and disconfirming test stated), giving six joint observations. C_evidence=(-2.4, 0.4, 2.6), C_rationale=(-1.0, 1.2), D_process=(0.72, 0.20, 0.08), D_explanation=(0.74, 0.26), and E=(0.56, 0.31, 0.13) encode stakes, start, and habit. Polished artifacts can mimic rationale while hiding process, revision interviews surface behavior and tradeoff reasoning, and repeated centering without fresh interviews calcifies; this is an illustrative factored categorical POMDP, not a validated selection instrument or empirical forecast.

## StateSpaceBlock
s_process[3,1,type=float]
s_explanation[2,1,type=float]
o_evidence[3,1,type=int]
o_rationale[2,1,type=int]
u[3,1,type=int]
A_evidence[3,3,2,type=float]
A_rationale[2,3,2,type=float]
B_process[3,3,3,type=float]
B_explanation[3,2,2,type=float]
C_evidence[3,type=float]
C_rationale[2,type=float]
D_process[3,type=float]
D_explanation[2,type=float]
E[3,type=float]

## Connections
D_process>s_process
D_explanation>s_explanation
(s_process,u)>B_process
(s_explanation,u)>B_explanation
(s_process,s_explanation)>A_evidence
A_evidence>o_evidence
C_evidence>o_evidence
(s_process,s_explanation)>A_rationale
A_rationale>o_rationale
C_rationale>o_rationale
B_process>s_process
B_explanation>s_explanation

## InitialParameterization
# A_evidence[process_evidence, s_process, s_explanation]: probabilities over [finished-only, revision/rationale, confirmed judgment] sum to 1 per pair. Opaque+shallow reads finished-only 0.66; opaque+deep reads rationale 0.34 and finished 0.58; observed+deep reads rationale 0.66 and confirmed 0.20; verified+deep reads confirmed judgment 0.78.
# A_rationale[rationale_quality, s_process, s_explanation]: sums to 1 over [vague, tradeoff+disconfirming]. Shallow explanation reads vague 0.88/0.76/0.66 across process stages; deep explanation reads deep 0.58/0.76/0.92.

A_evidence={
 ((0.66,0.58),(0.36,0.14),(0.24,0.04)),
 ((0.27,0.34),(0.52,0.66),(0.42,0.18)),
 ((0.07,0.08),(0.12,0.20),(0.34,0.78))
}

A_rationale={
 ((0.88,0.42),(0.76,0.24),(0.66,0.08)),
 ((0.12,0.58),(0.24,0.76),(0.34,0.92))
}

# B_process[u, next_process, previous_process]: action slices u0 artifact, u1 revision interview, u2 center revision history; previous columns sum to 1. u0 keeps opaque 0.82 and regresses observed/verified; u1 gives opaque→observed 0.64, observed→verified 0.48, verified retention 0.48; u2 gives observed→verified 0.78, but verified→observed 0.50 with only 0.42 staying verified.
# B_explanation[u, next_explanation, previous_explanation]: 2x2 per action, columns sum to 1. u0 keeps shallow 0.84; u1 builds deep 0.58 from shallow and retains deep 0.84; u2 builds deep 0.46 from shallow and retains deep 0.78.

B_process={
 ((0.82,0.50,0.34),(0.13,0.36,0.44),(0.05,0.14,0.22)),
 ((0.20,0.08,0.10),(0.64,0.44,0.42),(0.16,0.48,0.48)),
 ((0.52,0.04,0.08),(0.32,0.18,0.50),(0.16,0.78,0.42))
}

B_explanation={
 ((0.84,0.50),(0.16,0.50)),
 ((0.42,0.16),(0.58,0.84)),
 ((0.54,0.22),(0.46,0.78))
}

# C_evidence=(−2.4, 0.4, 2.6); C_rationale=(−1.0, 1.2). Joint preference sums modalities.

C_evidence={(-2.40, 0.40, 2.60)}

C_rationale={(-1.00, 1.20)}

# D_process=(0.72, 0.20, 0.08); D_explanation=(0.74, 0.26).

D_process={(0.72, 0.20, 0.08)}

D_explanation={(0.74, 0.26)}

# E=(0.56, 0.31, 0.13) over artifact judging, interview, center revision history.

E={(0.56, 0.31, 0.13)}

## Equations
# Factored categorical POMDP for Revision-History Talent Signal:
# Joint hidden state s = (s_process, s_explanation) with cardinalities 3 x 2 = 6;
# joint observation o = (o_evidence, o_rationale) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_evidence[o_evidence | s_process, s_explanation] * A_rationale[o_rationale | s_process, s_explanation]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_process[s_process' | s_process, u] * B_explanation[s_explanation' | s_explanation, u]
# Preference sums across modalities:
#   C(o) = C_evidence[o_evidence] + C_rationale[o_rationale] = (-2.40,0.40,2.60)[evidence] + (-1.00,1.20)[rationale].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Artifact judging (u0) keeps process opaque (0.82) and explanation shallow (0.84); revision interviews (u1) surface process from opaque (0.64 to observed) and deepen explanation (0.58 shallow→deep) but may leave judgment observed (0.44 observed, 0.48 verified). Centering revision history (u2) converts observed process into verified judgment (0.78) and deepens explanation (0.46), but repeated centering from verified erodes back to observed 0.50 with only 0.42 staying verified and calcifies explanation (deep→shallow 0.22). Two modalities keep process evidence separate from rationale quality; polished artifacts emit rationale 0.27–0.34 while opaque and shallow explanations read vague 0.66–0.88.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M36.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_process=HiddenStateFactor0
s_explanation=HiddenStateFactor1
o_evidence=ObservationModality0
o_rationale=ObservationModality1
u=Action
A_evidence=LikelihoodMatrixModality0
A_rationale=LikelihoodMatrixModality1
B_process=TransitionMatrixFactor0
B_explanation=TransitionMatrixFactor1
C_evidence=PreferenceModality0
C_rationale=PreferenceModality1
D_process=PriorFactor0
D_explanation=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_process: action_next_state_previous_state
b_tensor_order_explanation: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Revision-History Talent Signal v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M36 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
