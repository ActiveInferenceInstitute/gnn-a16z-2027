# GNN Model: Inverse-Question World Model

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Inverse-Question World Model

## ModelAnnotation

This is a custom factored categorical POMDP of the world-model intuition thesis in "AI will start to see straight to the answer": a scientific research lead uses two state factors (s_grounding size 3: unverified_guess, checkable_candidate, verified_insight; s_verification_context size 4 crossing slow or fast verification access with brittle or grounded world-model calibration) and two observation modalities (o_answer size 3 and o_calibration size 2). Action u chooses forward simulation, inverse questioning, or a fast physical check; A_answer and A_calibration encode confident confabulation and ambiguous-check confusions, while B_grounding and B_verification_context encode assumption lock-in, candidate generation, verification conversion, disturbance, and calibration feedback. C_answer=(-1.8, 0.1, 1.5) and C_calibration=(-0.8, 0.9) rank verified calibrated answers highest, D starts mostly unverified and slow/brittle, and E=(0.46, 0.30, 0.24) favors forward simulation. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_grounding[3,1,type=float]
s_verification_context[4,1,type=float]
o_answer[3,1,type=int]
o_calibration[2,1,type=int]
u[3,1,type=int]
A_answer[3, 3, 4,type=float]
A_calibration[2, 3, 4,type=float]
B_grounding[3,3,3,type=float]
B_verification_context[3,4,4,type=float]
C_answer[3,type=float]
C_calibration[2,type=float]
D_grounding[3,type=float]
D_verification_context[4,type=float]
E[3,type=float]

## Connections

D_grounding>s_grounding
D_verification_context>s_verification_context
(s_grounding,u)>B_grounding
(s_verification_context,u)>B_verification_context
(s_grounding,s_verification_context)>A_answer
A_answer>o_answer
C_answer>o_answer
(s_grounding,s_verification_context)>A_calibration
A_calibration>o_calibration
C_calibration>o_calibration
B_grounding>s_grounding
B_verification_context>s_verification_context

## InitialParameterization

# A_answer and A_calibration encode noisy grounding and calibration readouts: fluent answers from unverified guesses can look testable or verified, checkable candidates can look ungrounded when checks are ambiguous, and calibrated grounding is harder to read in slow or brittle contexts. B_grounding and B_verification_context encode tool-specific conversion, disturbance, access building, and model grounding. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_answer rows are o_answer outcomes ['ungrounded_answer', 'testable_lead', 'verified_answer']; columns are (s_grounding, s_verification_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [unverified_guess: 0,0->ungrounded_answer 0.42; 0,1->ungrounded_answer 0.48; 0,2->ungrounded_answer 0.38; 0,3->ungrounded_answer 0.44] [checkable_candidate: 1,0->testable_lead 0.58; 1,1->testable_lead 0.58; 1,2->testable_lead 0.58; 1,3->testable_lead 0.58] [verified_insight: 2,0->verified_answer 0.75; 2,1->verified_answer 0.72; 2,2->verified_answer 0.75; 2,3->verified_answer 0.72]
# A_calibration rows are o_calibration outcomes ['confabulation_prone', 'calibrated_grounding']; columns are (s_grounding, s_verification_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [unverified_guess: 0,0->confabulation_prone 0.94; 0,1->confabulation_prone 0.82; 0,2->confabulation_prone 0.88; 0,3->confabulation_prone 0.76] [checkable_candidate: 1,0->confabulation_prone 0.64; 1,1->confabulation_prone 0.52; 1,2->confabulation_prone 0.58; 1,3->calibrated_grounding 0.54] [verified_insight: 2,0->calibrated_grounding 0.72; 2,1->calibrated_grounding 0.84; 2,2->calibrated_grounding 0.78; 2,3->calibrated_grounding 0.9]
# B_grounding rows are next s_grounding levels ['unverified_guess', 'checkable_candidate', 'verified_insight'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Run forward simulation: unverified_guess->unverified_guess 0.68; checkable_candidate->checkable_candidate 0.62; verified_insight->verified_insight 0.8
#   u1 Ask inverse question: unverified_guess->checkable_candidate 0.66; checkable_candidate->checkable_candidate 0.54; verified_insight->checkable_candidate 0.44
#   u2 Run fast physical check: unverified_guess->unverified_guess 0.7; checkable_candidate->verified_insight 0.78; verified_insight->verified_insight 0.56
# B_verification_context rows are next s_verification_context levels ['slow_brittle_verification', 'slow_grounded_verification', 'fast_brittle_verification', 'fast_grounded_verification'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Run forward simulation: slow_brittle_verification->slow_brittle_verification 0.5016; slow_grounded_verification->slow_grounded_verification 0.4408; fast_brittle_verification->slow_brittle_verification 0.3828; fast_grounded_verification->slow_grounded_verification 0.3364
#   u1 Ask inverse question: slow_brittle_verification->slow_brittle_verification 0.396; slow_grounded_verification->slow_grounded_verification 0.396; fast_brittle_verification->fast_brittle_verification 0.336; fast_grounded_verification->fast_grounded_verification 0.336
#   u2 Run fast physical check: slow_brittle_verification->slow_grounded_verification 0.336; slow_grounded_verification->slow_grounded_verification 0.456; fast_brittle_verification->fast_grounded_verification 0.4704; fast_grounded_verification->fast_grounded_verification 0.6384
# C_answer over ['ungrounded_answer', 'testable_lead', 'verified_answer']: {(-1.8, 0.1, 1.5)}
# C_calibration over ['confabulation_prone', 'calibrated_grounding']: {(-0.8, 0.9)}
# D_grounding over ['unverified_guess', 'checkable_candidate', 'verified_insight']: {(0.6, 0.27, 0.13)}
# D_verification_context over ['slow_brittle_verification', 'slow_grounded_verification', 'fast_brittle_verification', 'fast_grounded_verification']: {(0.276, 0.184, 0.324, 0.216)}
# E over actions Run forward simulation, Ask inverse question, Run fast physical check: {(0.46, 0.3, 0.24)}

A_answer={
  ((0.4200, 0.4800, 0.3800, 0.4400), (0.1800, 0.2400, 0.1800, 0.2400), (0.0192, 0.0400, 0.0192, 0.0400)),
  ((0.3400, 0.3400, 0.3800, 0.3800), (0.5800, 0.5800, 0.5800, 0.5800), (0.2308, 0.2400, 0.2308, 0.2400)),
  ((0.2400, 0.1800, 0.2400, 0.1800), (0.2400, 0.1800, 0.2400, 0.1800), (0.7500, 0.7200, 0.7500, 0.7200))
}

A_calibration={
  ((0.9400, 0.8200, 0.8800, 0.7600), (0.6400, 0.5200, 0.5800, 0.4600), (0.2800, 0.1600, 0.2200, 0.1000)),
  ((0.0600, 0.1800, 0.1200, 0.2400), (0.3600, 0.4800, 0.4200, 0.5400), (0.7200, 0.8400, 0.7800, 0.9000))
}

B_grounding={
  ((0.6800, 0.1400, 0.0600), (0.2400, 0.6200, 0.1400), (0.0800, 0.2400, 0.8000)),
  ((0.2400, 0.1800, 0.2400), (0.6600, 0.5400, 0.4400), (0.1000, 0.2800, 0.3200)),
  ((0.7000, 0.0400, 0.1200), (0.2000, 0.1800, 0.3200), (0.1000, 0.7800, 0.5600))
}

B_verification_context={
  ((0.5016, 0.3192, 0.3828, 0.2436), (0.2584, 0.4408, 0.1972, 0.3364), (0.1584, 0.1008, 0.2772, 0.1764), (0.0816, 0.1392, 0.1428, 0.2436)),
  ((0.3960, 0.2640, 0.2640, 0.1760), (0.2640, 0.3960, 0.1760, 0.2640), (0.2040, 0.1360, 0.3360, 0.2240), (0.1360, 0.2040, 0.2240, 0.3360)),
  ((0.2640, 0.1440, 0.0704, 0.0384), (0.3360, 0.4560, 0.0896, 0.1216), (0.1760, 0.0960, 0.3696, 0.2016), (0.2240, 0.3040, 0.4704, 0.6384))
}

C_answer={(-1.8000, 0.1000, 1.5000)}
C_calibration={(-0.8000, 0.9000)}
D_grounding={(0.6000, 0.2700, 0.1300)}
D_verification_context={(0.2760, 0.1840, 0.3240, 0.2160)}
E={(0.4600, 0.3000, 0.2400)}

## Equations

# Factored categorical POMDP for Inverse-Question World Model (idea M19):
# Joint hidden state s = (s_grounding, s_verification_context) with 12 joint states; joint observation o = (o_answer, o_calibration) with 6 joint observations.
# Observation likelihood: P(o | s) = A_answer[o_answer | s_grounding, s_verification_context] * A_calibration[o_calibration | s_grounding, s_verification_context] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_grounding[s_grounding' | s_grounding, u] * B_verification_context[s_verification_context' | s_verification_context, u].
# Preference: C(o) = C_answer[o_answer] + C_calibration[o_calibration]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.46, 0.3, 0.24)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards grounded verified answers and calibrated model behavior; epistemic value rewards inverse questions from unverified guesses and physical checks from checkable candidates. Forward simulation preserves verified insight, inverse questioning generates candidates but can disturb verified insight, and fast physical checks convert checkable candidates while risking wasted or misleading checks from vague guesses.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M19.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_grounding=HiddenStateFactor0
s_verification_context=HiddenStateFactor1
o_answer=ObservationModality0
o_calibration=ObservationModality1
u=Action
A_answer=LikelihoodMatrixModality0
A_calibration=LikelihoodMatrixModality1
B_grounding=TransitionMatrixFactor0
B_verification_context=TransitionMatrixFactor1
C_answer=PreferenceModality0
C_calibration=PreferenceModality1
D_grounding=PriorFactor0
D_verification_context=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_grounding: action_next_state_previous_state
b_tensor_order_verification_context: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Inverse-Question World Model v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M19 (Scott Duke Kominers: "AI will start to see straight to the answer").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
