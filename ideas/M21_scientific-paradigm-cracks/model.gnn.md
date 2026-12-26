# GNN Model: Anomaly-Replication Paradigm Probe

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Anomaly-Replication Paradigm Probe

## ModelAnnotation

This is a custom factored categorical POMDP of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show": a scientific community lead acts on two state factors (s_epistemic_status size 3: dismissed_fringe, replicated_contested, paradigm_crack; s_evidence_context size 4 crossing single-lab or multi-lab replication depth with theory accommodated or strained) and two observation modalities (o_replication_signal size 3 and o_theory_pressure size 2). Action u chooses dismissal as fringe, independent replication, or theoretical reconciliation; A_replication_signal and A_theory_pressure encode noisy positive fringe reports and contested crack readouts, while B_epistemic_status and B_evidence_context encode dismissal collapse, replication/theory conversion, opening of contestation, and backsliding. C_replication_signal=(-1.8, 0.05, 1.5) and C_theory_pressure=(-0.6, 0.9) rank firm replicated results with unreconciled tension highest, D starts mostly dismissed with single-lab accommodated context, and E=(0.46, 0.32, 0.22) reflects dismissal bias. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_epistemic_status[3,1,type=float]
s_evidence_context[4,1,type=float]
o_replication_signal[3,1,type=int]
o_theory_pressure[2,1,type=int]
u[3,1,type=int]
A_replication_signal[3, 3, 4,type=float]
A_theory_pressure[2, 3, 4,type=float]
B_epistemic_status[3,3,3,type=float]
B_evidence_context[3,4,4,type=float]
C_replication_signal[3,type=float]
C_theory_pressure[2,type=float]
D_epistemic_status[3,type=float]
D_evidence_context[4,type=float]
E[3,type=float]

## Connections

D_epistemic_status>s_epistemic_status
D_evidence_context>s_evidence_context
(s_epistemic_status,u)>B_epistemic_status
(s_evidence_context,u)>B_evidence_context
(s_epistemic_status,s_evidence_context)>A_replication_signal
A_replication_signal>o_replication_signal
C_replication_signal>o_replication_signal
(s_epistemic_status,s_evidence_context)>A_theory_pressure
A_theory_pressure>o_theory_pressure
C_theory_pressure>o_theory_pressure
B_epistemic_status>s_epistemic_status
B_evidence_context>s_evidence_context

## InitialParameterization

# A_replication_signal and A_theory_pressure encode noisy epistemic readouts: fringe reports emit noisy positive signals, failed/contested replication reads dismissible, cracks remain contested as replication-in-progress, and theory pressure rises with multi-lab evidence and strained theory context. B_epistemic_status and B_evidence_context encode dismissal collapse, replication/theory conversion, contestation reopening, and backsliding. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_replication_signal rows are o_replication_signal outcomes ['dismissible_claim', 'replication_in_progress', 'firm_replicated_result']; columns are (s_epistemic_status, s_evidence_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [dismissed_fringe: 0,0->dismissible_claim 0.6; 0,1->dismissible_claim 0.6; 0,2->dismissible_claim 0.56; 0,3->dismissible_claim 0.56] [replicated_contested: 1,0->replication_in_progress 0.56; 1,1->replication_in_progress 0.52; 1,2->replication_in_progress 0.48; 1,3->replication_in_progress 0.44] [paradigm_crack: 2,0->firm_replicated_result 0.56; 2,1->firm_replicated_result 0.6; 2,2->firm_replicated_result 0.68; 2,3->firm_replicated_result 0.72]
# A_theory_pressure rows are o_theory_pressure outcomes ['domesticated_explanation', 'unreconciled_tension']; columns are (s_epistemic_status, s_evidence_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [dismissed_fringe: 0,0->domesticated_explanation 0.88; 0,1->domesticated_explanation 0.58; 0,2->domesticated_explanation 0.76; 0,3->unreconciled_tension 0.54] [replicated_contested: 1,0->domesticated_explanation 0.68; 1,1->unreconciled_tension 0.62; 1,2->domesticated_explanation 0.56; 1,3->unreconciled_tension 0.74] [paradigm_crack: 2,0->unreconciled_tension 0.52; 2,1->unreconciled_tension 0.82; 2,2->unreconciled_tension 0.64; 2,3->unreconciled_tension 0.92]
# B_epistemic_status rows are next s_epistemic_status levels ['dismissed_fringe', 'replicated_contested', 'paradigm_crack'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Dismiss as fringe: dismissed_fringe->dismissed_fringe 0.86; replicated_contested->dismissed_fringe 0.58; paradigm_crack->dismissed_fringe 0.46
#   u1 Attempt independent replication: dismissed_fringe->replicated_contested 0.5; replicated_contested->paradigm_crack 0.48; paradigm_crack->replicated_contested 0.62
#   u2 Seek theoretical reconciliation: dismissed_fringe->dismissed_fringe 0.48; replicated_contested->paradigm_crack 0.8; paradigm_crack->replicated_contested 0.48
# B_evidence_context rows are next s_evidence_context levels ['single_lab_accommodated', 'single_lab_theory_strained', 'multi_lab_accommodated', 'multi_lab_theory_strained'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Dismiss as fringe: single_lab_accommodated->single_lab_accommodated 0.6396; single_lab_theory_strained->single_lab_accommodated 0.4592; multi_lab_accommodated->single_lab_accommodated 0.4836; multi_lab_theory_strained->single_lab_accommodated 0.3472
#   u1 Attempt independent replication: single_lab_accommodated->multi_lab_accommodated 0.3364; single_lab_theory_strained->multi_lab_theory_strained 0.348; multi_lab_accommodated->multi_lab_accommodated 0.4524; multi_lab_theory_strained->multi_lab_theory_strained 0.468
#   u2 Seek theoretical reconciliation: single_lab_accommodated->single_lab_accommodated 0.4176; single_lab_theory_strained->single_lab_theory_strained 0.4752; multi_lab_accommodated->single_lab_accommodated 0.3016; multi_lab_theory_strained->single_lab_theory_strained 0.3432
# C_replication_signal over ['dismissible_claim', 'replication_in_progress', 'firm_replicated_result']: {(-1.8, 0.05, 1.5)}
# C_theory_pressure over ['domesticated_explanation', 'unreconciled_tension']: {(-0.6, 0.9)}
# D_epistemic_status over ['dismissed_fringe', 'replicated_contested', 'paradigm_crack']: {(0.68, 0.22, 0.1)}
# D_evidence_context over ['single_lab_accommodated', 'single_lab_theory_strained', 'multi_lab_accommodated', 'multi_lab_theory_strained']: {(0.396, 0.264, 0.204, 0.136)}
# E over actions Dismiss as fringe, Attempt independent replication, Seek theoretical reconciliation: {(0.46, 0.32, 0.22)}

A_replication_signal={
  ((0.6000, 0.6000, 0.5600, 0.5600), (0.2000, 0.2000, 0.1600, 0.1600), (0.0600, 0.0600, 0.0200, 0.0200)),
  ((0.3200, 0.2800, 0.2400, 0.2000), (0.5600, 0.5200, 0.4800, 0.4400), (0.3800, 0.3400, 0.3000, 0.2600)),
  ((0.0800, 0.1200, 0.2000, 0.2400), (0.2400, 0.2800, 0.3600, 0.4000), (0.5600, 0.6000, 0.6800, 0.7200))
}

A_theory_pressure={
  ((0.8800, 0.5800, 0.7600, 0.4600), (0.6800, 0.3800, 0.5600, 0.2600), (0.4800, 0.1800, 0.3600, 0.0800)),
  ((0.1200, 0.4200, 0.2400, 0.5400), (0.3200, 0.6200, 0.4400, 0.7400), (0.5200, 0.8200, 0.6400, 0.9200))
}

B_epistemic_status={
  ((0.8600, 0.5800, 0.4600), (0.1000, 0.3000, 0.3400), (0.0400, 0.1200, 0.2000)),
  ((0.3400, 0.0800, 0.1400), (0.5000, 0.4400, 0.6200), (0.1600, 0.4800, 0.2400)),
  ((0.4800, 0.0400, 0.2400), (0.3400, 0.1600, 0.4800), (0.1800, 0.8000, 0.2800))
}

B_evidence_context={
  ((0.6396, 0.4592, 0.4836, 0.3472), (0.1804, 0.3608, 0.1364, 0.2728), (0.1404, 0.1008, 0.2964, 0.2128), (0.0396, 0.0792, 0.0836, 0.1672)),
  ((0.2436, 0.1680, 0.1276, 0.0880), (0.1764, 0.2520, 0.0924, 0.1320), (0.3364, 0.2320, 0.4524, 0.3120), (0.2436, 0.3480, 0.3276, 0.4680)),
  ((0.4176, 0.2448, 0.3016, 0.1768), (0.3024, 0.4752, 0.2184, 0.3432), (0.1624, 0.0952, 0.2784, 0.1632), (0.1176, 0.1848, 0.2016, 0.3168))
}

C_replication_signal={(-1.8000, 0.0500, 1.5000)}
C_theory_pressure={(-0.6000, 0.9000)}
D_epistemic_status={(0.6800, 0.2200, 0.1000)}
D_evidence_context={(0.3960, 0.2640, 0.2040, 0.1360)}
E={(0.4600, 0.3200, 0.2200)}

## Equations

# Factored categorical POMDP for Anomaly-Replication Paradigm Probe (idea M21):
# Joint hidden state s = (s_epistemic_status, s_evidence_context) with 12 joint states; joint observation o = (o_replication_signal, o_theory_pressure) with 6 joint observations.
# Observation likelihood: P(o | s) = A_replication_signal[o_replication_signal | s_epistemic_status, s_evidence_context] * A_theory_pressure[o_theory_pressure | s_epistemic_status, s_evidence_context] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_epistemic_status[s_epistemic_status' | s_epistemic_status, u] * B_evidence_context[s_evidence_context' | s_evidence_context, u].
# Preference: C(o) = C_replication_signal[o_replication_signal] + C_theory_pressure[o_theory_pressure]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.46, 0.32, 0.22)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards firm replicated results and unreconciled theory pressure; epistemic value rewards independent replication from dismissed fringe and theory work that tests whether replicated results resist explanation. Dismissal collapses toward the least-preferred observation; further replication reopens contestation at a crack while theory work can domesticate it.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M21.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=20

## ActInfOntologyAnnotation

s_epistemic_status=HiddenStateFactor0
s_evidence_context=HiddenStateFactor1
o_replication_signal=ObservationModality0
o_theory_pressure=ObservationModality1
u=Action
A_replication_signal=LikelihoodMatrixModality0
A_theory_pressure=LikelihoodMatrixModality1
B_epistemic_status=TransitionMatrixFactor0
B_evidence_context=TransitionMatrixFactor1
C_replication_signal=PreferenceModality0
C_theory_pressure=PreferenceModality1
D_epistemic_status=PriorFactor0
D_evidence_context=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_epistemic_status: action_next_state_previous_state
b_tensor_order_evidence_context: action_next_state_previous_state
num_timesteps: 20
gamma: 16.0

## Footer

Anomaly-Replication Paradigm Probe v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M21 (Tom Hollands: "Cracks in the scientific paradigm begin to show").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
