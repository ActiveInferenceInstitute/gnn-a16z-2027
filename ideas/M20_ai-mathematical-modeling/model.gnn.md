# GNN Model: Model-Formulation Search Loop

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Model-Formulation Search Loop

## ModelAnnotation

This is a custom factored categorical POMDP of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling": a modeling lead works with two state factors (s_formulation size 3: ill_posed_bloated, promising_candidate, balanced_model; s_quality_context size 4 crossing misses or retains salient features with intractable or tractable solvability) and two observation modalities (o_sharpness size 3 and o_tractability_signal size 2). Action u chooses hand-formulation from experience, AI generation of alternatives, or stress-testing against the real-world problem; A_sharpness and A_tractability_signal encode toy-case sharpness and partial-promise confusions, while B_formulation and B_quality_context encode slow consolidation, rapid churn, and stress-test promotion/demotion. C_sharpness=(-1.8, 0.1, 1.5) and C_tractability_signal=(-0.8, 0.9) rank sharp tractable models highest, D starts ill-posed with poor quality context, and E=(0.40, 0.36, 0.24) favors hand-formulation and AI novelty over stress-testing. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_formulation[3,1,type=float]
s_quality_context[4,1,type=float]
o_sharpness[3,1,type=int]
o_tractability_signal[2,1,type=int]
u[3,1,type=int]
A_sharpness[3, 3, 4,type=float]
A_tractability_signal[2, 3, 4,type=float]
B_formulation[3,3,3,type=float]
B_quality_context[3,4,4,type=float]
C_sharpness[3,type=float]
C_tractability_signal[2,type=float]
D_formulation[3,type=float]
D_quality_context[4,type=float]
E[3,type=float]

## Connections

D_formulation>s_formulation
D_quality_context>s_quality_context
(s_formulation,u)>B_formulation
(s_quality_context,u)>B_quality_context
(s_formulation,s_quality_context)>A_sharpness
A_sharpness>o_sharpness
C_sharpness>o_sharpness
(s_formulation,s_quality_context)>A_tractability_signal
A_tractability_signal>o_tractability_signal
C_tractability_signal>o_tractability_signal
B_formulation>s_formulation
B_quality_context>s_quality_context

## InitialParameterization

# A_sharpness and A_tractability_signal encode noisy sharpness and tractability readouts where toy cases can make bloated formulations look feasible and balanced models can still look partially promising under stress tests. B_formulation and B_quality_context encode human consolidation, AI trial-and-error churn, and real-world stress-test promotion or demotion. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_sharpness rows are o_sharpness outcomes ['uninformative_bloated', 'partial_prescription', 'sharp_prescription']; columns are (s_formulation, s_quality_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [ill_posed_bloated: 0,0->uninformative_bloated 0.6; 0,1->uninformative_bloated 0.58; 0,2->uninformative_bloated 0.54; 0,3->uninformative_bloated 0.52] [promising_candidate: 1,0->partial_prescription 0.56; 1,1->partial_prescription 0.52; 1,2->partial_prescription 0.56; 1,3->partial_prescription 0.52] [balanced_model: 2,0->sharp_prescription 0.58; 2,1->sharp_prescription 0.64; 2,2->sharp_prescription 0.64; 2,3->sharp_prescription 0.7]
# A_tractability_signal rows are o_tractability_signal outcomes ['intractable_expensive_signal', 'tractable_solvable_signal']; columns are (s_formulation, s_quality_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [ill_posed_bloated: 0,0->intractable_expensive_signal 0.88; 0,1->intractable_expensive_signal 0.76; 0,2->intractable_expensive_signal 0.8; 0,3->intractable_expensive_signal 0.68] [promising_candidate: 1,0->intractable_expensive_signal 0.64; 1,1->intractable_expensive_signal 0.52; 1,2->intractable_expensive_signal 0.56; 1,3->tractable_solvable_signal 0.56] [balanced_model: 2,0->tractable_solvable_signal 0.7; 2,1->tractable_solvable_signal 0.82; 2,2->tractable_solvable_signal 0.78; 2,3->tractable_solvable_signal 0.9]
# B_formulation rows are next s_formulation levels ['ill_posed_bloated', 'promising_candidate', 'balanced_model'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Hand-formulate from experience: ill_posed_bloated->ill_posed_bloated 0.7; promising_candidate->promising_candidate 0.46; balanced_model->balanced_model 0.66
#   u1 AI-generate alternatives: ill_posed_bloated->promising_candidate 0.48; promising_candidate->balanced_model 0.42; balanced_model->balanced_model 0.4
#   u2 Stress-test against problem: ill_posed_bloated->ill_posed_bloated 0.62; promising_candidate->balanced_model 0.68; balanced_model->balanced_model 0.42
# B_quality_context rows are next s_quality_context levels ['misses_salient_intractable', 'misses_salient_tractable', 'retains_salient_intractable', 'retains_salient_tractable'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Hand-formulate from experience: misses_salient_intractable->misses_salient_intractable 0.4608; misses_salient_tractable->misses_salient_tractable 0.3456; retains_salient_intractable->retains_salient_intractable 0.4032; retains_salient_tractable->retains_salient_tractable 0.3024
#   u1 AI-generate alternatives: misses_salient_intractable->misses_salient_tractable 0.3024; misses_salient_tractable->misses_salient_tractable 0.3696; retains_salient_intractable->retains_salient_tractable 0.3024; retains_salient_tractable->retains_salient_tractable 0.3696
#   u2 Stress-test against problem: misses_salient_intractable->retains_salient_intractable 0.372; misses_salient_tractable->retains_salient_tractable 0.42; retains_salient_intractable->retains_salient_intractable 0.496; retains_salient_tractable->retains_salient_tractable 0.56
# C_sharpness over ['uninformative_bloated', 'partial_prescription', 'sharp_prescription']: {(-1.8, 0.1, 1.5)}
# C_tractability_signal over ['intractable_expensive_signal', 'tractable_solvable_signal']: {(-0.8, 0.9)}
# D_formulation over ['ill_posed_bloated', 'promising_candidate', 'balanced_model']: {(0.64, 0.24, 0.12)}
# D_quality_context over ['misses_salient_intractable', 'misses_salient_tractable', 'retains_salient_intractable', 'retains_salient_tractable']: {(0.319, 0.261, 0.231, 0.189)}
# E over actions Hand-formulate from experience, AI-generate alternatives, Stress-test against problem: {(0.4, 0.36, 0.24)}

A_sharpness={
  ((0.6000, 0.5800, 0.5400, 0.5200), (0.2400, 0.2200, 0.1800, 0.1600), (0.1200, 0.1000, 0.0600, 0.0400)),
  ((0.3200, 0.2800, 0.3200, 0.2800), (0.5600, 0.5200, 0.5600, 0.5200), (0.3000, 0.2600, 0.3000, 0.2600)),
  ((0.0800, 0.1400, 0.1400, 0.2000), (0.2000, 0.2600, 0.2600, 0.3200), (0.5800, 0.6400, 0.6400, 0.7000))
}

A_tractability_signal={
  ((0.8800, 0.7600, 0.8000, 0.6800), (0.6400, 0.5200, 0.5600, 0.4400), (0.3000, 0.1800, 0.2200, 0.1000)),
  ((0.1200, 0.2400, 0.2000, 0.3200), (0.3600, 0.4800, 0.4400, 0.5600), (0.7000, 0.8200, 0.7800, 0.9000))
}

B_formulation={
  ((0.7000, 0.1200, 0.1000), (0.2200, 0.4600, 0.2400), (0.0800, 0.4200, 0.6600)),
  ((0.3000, 0.2200, 0.2200), (0.4800, 0.3600, 0.3800), (0.2200, 0.4200, 0.4000)),
  ((0.6200, 0.0800, 0.1800), (0.2800, 0.2400, 0.4000), (0.1000, 0.6800, 0.4200))
}

B_quality_context={
  ((0.4608, 0.2944, 0.3168, 0.2024), (0.1792, 0.3456, 0.1232, 0.2376), (0.2592, 0.1656, 0.4032, 0.2576), (0.1008, 0.1944, 0.1568, 0.3024)),
  ((0.2576, 0.1904, 0.2024, 0.1496), (0.3024, 0.3696, 0.2376, 0.2904), (0.2024, 0.1496, 0.2576, 0.1904), (0.2376, 0.2904, 0.3024, 0.3696)),
  ((0.2480, 0.1200, 0.1240, 0.0600), (0.1520, 0.2800, 0.0760, 0.1400), (0.3720, 0.1800, 0.4960, 0.2400), (0.2280, 0.4200, 0.3040, 0.5600))
}

C_sharpness={(-1.8000, 0.1000, 1.5000)}
C_tractability_signal={(-0.8000, 0.9000)}
D_formulation={(0.6400, 0.2400, 0.1200)}
D_quality_context={(0.3190, 0.2610, 0.2310, 0.1890)}
E={(0.4000, 0.3600, 0.2400)}

## Equations

# Factored categorical POMDP for Model-Formulation Search Loop (idea M20):
# Joint hidden state s = (s_formulation, s_quality_context) with 12 joint states; joint observation o = (o_sharpness, o_tractability_signal) with 6 joint observations.
# Observation likelihood: P(o | s) = A_sharpness[o_sharpness | s_formulation, s_quality_context] * A_tractability_signal[o_tractability_signal | s_formulation, s_quality_context] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_formulation[s_formulation' | s_formulation, u] * B_quality_context[s_quality_context' | s_quality_context, u].
# Preference: C(o) = C_sharpness[o_sharpness] + C_tractability_signal[o_tractability_signal]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.4, 0.36, 0.24)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards formulation movement toward balanced_model with retained salient features and tractable solvability; epistemic value rewards AI generation from ill-posed states and stress tests from promising candidates. Hand-formulation consolidates, AI churn explores but can disturb balanced models, and stress-testing verifies salience but can demote oversimplified models.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M20.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=10

## ActInfOntologyAnnotation

s_formulation=HiddenStateFactor0
s_quality_context=HiddenStateFactor1
o_sharpness=ObservationModality0
o_tractability_signal=ObservationModality1
u=Action
A_sharpness=LikelihoodMatrixModality0
A_tractability_signal=LikelihoodMatrixModality1
B_formulation=TransitionMatrixFactor0
B_quality_context=TransitionMatrixFactor1
C_sharpness=PreferenceModality0
C_tractability_signal=PreferenceModality1
D_formulation=PriorFactor0
D_quality_context=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_formulation: action_next_state_previous_state
b_tensor_order_quality_context: action_next_state_previous_state
num_timesteps: 10
gamma: 16.0

## Footer

Model-Formulation Search Loop v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M20 (Tim Roughgarden: "AI-assisted mathematical modeling").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
