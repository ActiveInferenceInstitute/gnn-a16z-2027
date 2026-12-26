## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Sovereign Enterprise Reward Model

## ModelAnnotation
Curating proprietary decisions into training tasks and employee-defined rubrics moves a generic enterprise toward calibration, engaging a vertical partner fills expertise gaps, training a proprietary reward model converts calibration into sovereignty but disturbs deployed models when retrained, and in-house deployment/refinement holds sovereignty while stale data or rubrics pull it back. Hidden state is factored into 2 factors: s_intelligence_sovereignty (3) = ['generic_moat_exposed', 'data_rubric_ready_calibrating', 'sovereign_specialized_model'] tracking whether the enterprise relies on generic AI, has data/rubrics ready and a reward model calibrating, or owns specialized intelligence.; s_data_and_partner_base (4) = ['raw_in_house', 'raw_with_partner', 'ready_in_house', 'ready_with_partner'] tracking combined AI-ready data/rubric asset and vertical partner engagement.. Observations have 3 modalities: o_task_performance (3) = ['data_rubric_gap', 'emerging_specialization_gains', 'defensible_performance'] (Noisy enterprise evaluation signal where prompt tuning and rubric overfitting look like specialization.); o_rubric_fit_signal (2) = ['rubric_overfit_risk', 'held_out_book_generalization'] (Whether performance generalizes beyond the rubric it was calibrated on.); o_economics_moat (2) = ['inference_cost_high_or_data_leak', 'lower_cost_moat_protected'] (Whether specialization lowers inference cost and keeps proprietary feedback in-house.). Actions are: u0 Curate data and employee rubrics: Turn past decisions into training tasks and have employees define success rubrics.; u1 Engage vertical AI partner: Bring in a vertical partner such as legal, compliance, or payments specialists to fill expertise gaps.; u2 Train proprietary reward model: Train or tune an open-weight specialized reward model on the company's own book of business.; u3 Deploy and refine in-house: Put the specialized model to work on company workflows and keep feedback inside the enterprise.. Preferences sum modality log-preferences, priors factorize across state factors, and the habit prior is non-uniform. This is an illustrative factored categorical POMDP with 12 joint states and 12 joint observations, not an empirical forecast.

## StateSpaceBlock
s_intelligence_sovereignty[3,1,type=float]
s_data_and_partner_base[4,1,type=float]
o_task_performance[3,1,type=int]
o_rubric_fit_signal[2,1,type=int]
o_economics_moat[2,1,type=int]
u[4,1,type=int]
A_task_performance[3,3,4,type=float]
A_rubric_fit_signal[2,3,4,type=float]
A_economics_moat[2,3,4,type=float]
B_intelligence_sovereignty[4,3,3,type=float]
B_data_and_partner_base[4,4,4,type=float]
C_task_performance[3,type=float]
C_rubric_fit_signal[2,type=float]
C_economics_moat[2,type=float]
D_intelligence_sovereignty[3,type=float]
D_data_and_partner_base[4,type=float]
E[4,type=float]

## Connections
D_intelligence_sovereignty>s_intelligence_sovereignty
D_data_and_partner_base>s_data_and_partner_base
(s_intelligence_sovereignty,u)>B_intelligence_sovereignty
(s_data_and_partner_base,u)>B_data_and_partner_base
(s_intelligence_sovereignty,s_data_and_partner_base)>A_task_performance
(s_intelligence_sovereignty,s_data_and_partner_base)>A_rubric_fit_signal
(s_intelligence_sovereignty,s_data_and_partner_base)>A_economics_moat
A_task_performance>o_task_performance
A_rubric_fit_signal>o_rubric_fit_signal
A_economics_moat>o_economics_moat
C_task_performance>o_task_performance
C_rubric_fit_signal>o_rubric_fit_signal
C_economics_moat>o_economics_moat
B_intelligence_sovereignty>s_intelligence_sovereignty
B_data_and_partner_base>s_data_and_partner_base

## InitialParameterization
# Factored observation likelihoods A_<modality>[outcome, state_factor0, state_factor1, ...];
# every outcome distribution over axis 0 sums to 1 for each factor-state combination.
# Situation-specific mechanism: Curating proprietary decisions into training tasks and employee-defined rubrics moves a generic enterprise toward calibration, engaging a vertical partner fills expertise gaps, training a proprietary reward model converts calibration into sovereignty but disturbs deployed models when retrained, and in-house deployment/refinement holds sovereignty while stale data or rubrics pull it back.
# Authored illustrative priors, not fitted or estimated numbers; all probability vectors sum to one by construction.
# o_task_performance levels: 0=data_rubric_gap; 1=emerging_specialization_gains; 2=defensible_performance
#   representative columns: state(0, 0) -> (0.6336,0.3142,0.0522); state(2, 3) -> (0.0495,0.2017,0.7488)
A_task_performance={
 ((0.6336,0.606,0.5799,0.5513),(0.237,0.2176,0.1844,0.1685),(0.079,0.0716,0.0546,0.0495)),
 ((0.3142,0.3388,0.3443,0.3691),(0.4141,0.4285,0.3857,0.3973),(0.2385,0.2439,0.1975,0.2017)),
 ((0.0522,0.0552,0.0758,0.0796),(0.3489,0.3539,0.4299,0.4342),(0.6825,0.6845,0.7479,0.7488))
}
# o_rubric_fit_signal levels: 0=rubric_overfit_risk; 1=held_out_book_generalization
#   representative columns: state(0, 0) -> (0.88,0.12); state(2, 3) -> (0.16,0.84)
A_rubric_fit_signal={
 ((0.88,0.78,0.5,0.4),(0.72,0.62,0.34,0.24),(0.64,0.54,0.26,0.16)),
 ((0.12,0.22,0.5,0.6),(0.28,0.38,0.66,0.76),(0.36,0.46,0.74,0.84))
}
# o_economics_moat levels: 0=inference_cost_high_or_data_leak; 1=lower_cost_moat_protected
#   representative columns: state(0, 0) -> (0.86,0.14); state(2, 3) -> (0.18,0.82)
A_economics_moat={
 ((0.86,0.78,0.7,0.62),(0.66,0.58,0.5,0.42),(0.42,0.34,0.26,0.18)),
 ((0.14,0.22,0.3,0.38),(0.34,0.42,0.5,0.58),(0.58,0.66,0.74,0.82))
}

# Factor transition tensors B_<factor>: action slices outer, rows next state, columns previous state;
# each previous-state column sums to 1 per action. Uncontrolled factors use one 2D block wrapped once.
# Action indices: u0=Curate data and employee rubrics; u1=Engage vertical AI partner; u2=Train proprietary reward model; u3=Deploy and refine in-house
# s_intelligence_sovereignty levels: 0=generic_moat_exposed; 1=data_rubric_ready_calibrating; 2=sovereign_specialized_model
#   action 0 (Curate data and employee rubrics): prev0->(0.3,0.6,0.1) prev1->(0.12,0.54,0.34) prev2->(0.06,0.34,0.6)
#   action 1 (Engage vertical AI partner): prev0->(0.44,0.42,0.14) prev1->(0.1,0.44,0.46) prev2->(0.06,0.26,0.68)
#   action 2 (Train proprietary reward model): prev0->(0.68,0.24,0.08) prev1->(0.08,0.36,0.56) prev2->(0.1,0.46,0.44)
#   action 3 (Deploy and refine in-house): prev0->(0.74,0.2,0.06) prev1->(0.14,0.48,0.38) prev2->(0.04,0.22,0.74)
B_intelligence_sovereignty={
 ((0.3,0.12,0.06),(0.6,0.54,0.34),(0.1,0.34,0.6)),
 ((0.44,0.1,0.06),(0.42,0.44,0.26),(0.14,0.46,0.68)),
 ((0.68,0.08,0.1),(0.24,0.36,0.46),(0.08,0.56,0.44)),
 ((0.74,0.14,0.04),(0.2,0.48,0.22),(0.06,0.38,0.74))
}
# s_data_and_partner_base levels: 0=raw_in_house; 1=raw_with_partner; 2=ready_in_house; 3=ready_with_partner
#   action 0 (Curate data and employee rubrics): prev0->(0.2464,0.0336,0.6336,0.0864) prev1->(0.0336,0.2464,0.0864,0.6336) prev2->(0.0528,0.0072,0.8272,0.1128) prev3->(0.0072,0.0528,0.1128,0.8272)
#   action 1 (Engage vertical AI partner): prev0->(0.1248,0.3552,0.1352,0.3848) prev1->(0.024,0.456,0.026,0.494) prev2->(0.0312,0.0888,0.2288,0.6512) prev3->(0.006,0.114,0.044,0.836)
#   action 2 (Train proprietary reward model): prev0->(0.672,0.128,0.168,0.032) prev1->(0.08,0.72,0.02,0.18) prev2->(0.1344,0.0256,0.7056,0.1344) prev3->(0.016,0.144,0.084,0.756)
#   action 3 (Deploy and refine in-house): prev0->(0.6724,0.1476,0.1476,0.0324) prev1->(0.082,0.738,0.018,0.162) prev2->(0.0984,0.0216,0.7216,0.1584) prev3->(0.012,0.108,0.088,0.792)
B_data_and_partner_base={
 ((0.2464,0.0336,0.0528,0.0072),(0.0336,0.2464,0.0072,0.0528),(0.6336,0.0864,0.8272,0.1128),(0.0864,0.6336,0.1128,0.8272)),
 ((0.1248,0.024,0.0312,0.006),(0.3552,0.456,0.0888,0.114),(0.1352,0.026,0.2288,0.044),(0.3848,0.494,0.6512,0.836)),
 ((0.672,0.08,0.1344,0.016),(0.128,0.72,0.0256,0.144),(0.168,0.02,0.7056,0.084),(0.032,0.18,0.1344,0.756)),
 ((0.6724,0.082,0.0984,0.012),(0.1476,0.738,0.0216,0.108),(0.1476,0.018,0.7216,0.088),(0.0324,0.162,0.1584,0.792))
}

# Log-preferences C_<modality>[outcome], factor priors D_<factor>[level], habit E[action].
C_task_performance={(-2.3,-0.2,2.45)}  # ordered data_rubric_gap < emerging_specialization_gains < defensible_performance
C_rubric_fit_signal={(-0.15,0.4)}  # ordered rubric_overfit_risk < held_out_book_generalization
C_economics_moat={(-0.22,0.42)}  # ordered inference_cost_high_or_data_leak < lower_cost_moat_protected
D_intelligence_sovereignty={(0.54,0.3,0.16)}  # levels: generic_moat_exposed, data_rubric_ready_calibrating, sovereign_specialized_model
D_data_and_partner_base={(0.462,0.198,0.238,0.102)}  # levels: raw_in_house, raw_with_partner, ready_in_house, ready_with_partner
E={(0.3,0.16,0.22,0.32)}  # habit over actions: Curate data and employee rubrics, Engage vertical AI partner, Train proprietary reward model, Deploy and refine in-house

## Equations
# Factored categorical POMDP over 2 state factors (s_intelligence_sovereignty, s_data_and_partner_base) and 3 observation modalities:
#   P(o_task_performance, o_rubric_fit_signal, o_economics_moat | s_intelligence_sovereignty, s_data_and_partner_base) = A_task_performance[o_task_performance|s_intelligence_sovereignty, s_data_and_partner_base] * A_rubric_fit_signal[o_rubric_fit_signal|s_intelligence_sovereignty, s_data_and_partner_base] * A_economics_moat[o_economics_moat|s_intelligence_sovereignty, s_data_and_partner_base]
#   P(s_intelligence_sovereignty', s_data_and_partner_base' | s_intelligence_sovereignty, s_data_and_partner_base, u) = B_intelligence_sovereignty[s_intelligence_sovereignty'|s_intelligence_sovereignty,u] * B_data_and_partner_base[s_data_and_partner_base'|s_data_and_partner_base,u]
#   C(o_task_performance, o_rubric_fit_signal, o_economics_moat) = C_task_performance[o_task_performance] + C_rubric_fit_signal[o_rubric_fit_signal] + C_economics_moat[o_economics_moat]
# Joint belief q(s_t) is a distribution over the Cartesian product of the state factors; factor transitions are conditionally independent given action u.
# Prediction: q(s'|u) = prod_f B_f q(s_f), q(o|u) = prod_m A_m over predicted joint state; Bayesian belief update multiplies observation likelihoods across modalities and renormalizes.
# Expected utility EU(u) = sum_o q(o|u) C(o); state information gain IG(u) = I(S';O) under the predictive joint; neg-EFE(u) = EU(u) + IG(u); policy q(u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Mechanism for this situation: Curating proprietary decisions into training tasks and employee-defined rubrics moves a generic enterprise toward calibration, engaging a vertical partner fills expertise gaps, training a proprietary reward model converts calibration into sovereignty but disturbs deployed models when retrained, and in-house deployment/refinement holds sovereignty while stale data or rubrics pull it back.
# Exact t=0/t=1 worked decompositions and rollout traces are generated from these committed matrices in evidence, not hand-copied here.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_intelligence_sovereignty=HiddenStateFactor0
s_data_and_partner_base=HiddenStateFactor1
o_task_performance=ObservationModality0
o_rubric_fit_signal=ObservationModality1
o_economics_moat=ObservationModality2
u=Action
A_task_performance=LikelihoodMatrixModality0
A_rubric_fit_signal=LikelihoodMatrixModality1
A_economics_moat=LikelihoodMatrixModality2
B_intelligence_sovereignty=TransitionMatrixFactor0
B_data_and_partner_base=TransitionMatrixFactor1
C_task_performance=PreferenceModality0
C_rubric_fit_signal=PreferenceModality1
C_economics_moat=PreferenceModality2
D_intelligence_sovereignty=PriorFactor0
D_data_and_partner_base=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 12
num_actions: 4
num_factors: 2
num_modalities: 3
num_control_factors: 1
b_tensor_order_intelligence_sovereignty: action_next_state_previous_state
b_tensor_order_data_and_partner_base: action_next_state_previous_state
num_hidden_states_intelligence_sovereignty: 3
num_hidden_states_data_and_partner_base: 4
num_obs_task_performance: 3
num_obs_rubric_fit_signal: 2
num_obs_economics_moat: 2
num_timesteps: 12
gamma: 16.0

## Footer
Sovereign Enterprise Reward Model v6 - GNN representation of a16z Big Ideas 2027 idea M08. v6.0.0 architecture pass: custom factored categorical POMDP with multiple state factors, observation modalities, and actions; illustrative, not an empirical forecast.

## Signature
pending
