## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Goal-to-Experiment Business Loop

## ModelAnnotation
Simulation searches the option space from off-target states, live audits keep simulated environments calibrated, small live pilots validate promising candidates under customer exposure limits, and scaling a validated move records the decision while calibration drift pulls it back toward testing or simulation. Hidden state is factored into 2 factors: s_validation_state (3) = ['off_target_uncalibrated', 'promising_live_test', 'validated_outcome'] tracking whether the business goal is off-target, has a promising candidate under live test, or has a validated outcome.; s_calibration_and_option_space (4) = ['miscalibrated_familiar', 'miscalibrated_unexplored', 'calibrated_familiar', 'calibrated_unexplored'] tracking combined simulation-calibration quality and explored option-space breadth.. Observations have 3 modalities: o_goal_progress (3) = ['prediction_reality_gap', 'promising_unconfirmed_lift', 'validated_goal_progress'] (Noisy experiment readout where simulations and small pilots look promising.); o_calibration_signal (2) = ['sim_live_divergence', 'calibrated_prediction'] (Whether predicted experiment outcomes match live results.); o_experiment_breadth (2) = ['few_options_tried', 'broad_option_exploration'] (Whether the loop is exploring many options rather than a narrow familiar set.). Actions are: u0 Simulate candidates: Run many cheap experiments against simulated buyers or calibrated environments.; u1 Calibrate environment with live audit: Compare simulated predictions with live outcomes and keep environments calibrated.; u2 Run small live pilot: Expose the most promising candidate to a small live audience and compare prediction with reality.; u3 Scale validated move with audit record: Roll the proven move out to customers and record what was tried and why.. Preferences sum modality log-preferences, priors factorize across state factors, and the habit prior is non-uniform. This is an illustrative factored categorical POMDP with 12 joint states and 12 joint observations, not an empirical forecast.

## StateSpaceBlock
s_validation_state[3,1,type=float]
s_calibration_and_option_space[4,1,type=float]
o_goal_progress[3,1,type=int]
o_calibration_signal[2,1,type=int]
o_experiment_breadth[2,1,type=int]
u[4,1,type=int]
A_goal_progress[3,3,4,type=float]
A_calibration_signal[2,3,4,type=float]
A_experiment_breadth[2,3,4,type=float]
B_validation_state[4,3,3,type=float]
B_calibration_and_option_space[4,4,4,type=float]
C_goal_progress[3,type=float]
C_calibration_signal[2,type=float]
C_experiment_breadth[2,type=float]
D_validation_state[3,type=float]
D_calibration_and_option_space[4,type=float]
E[4,type=float]

## Connections
D_validation_state>s_validation_state
D_calibration_and_option_space>s_calibration_and_option_space
(s_validation_state,u)>B_validation_state
(s_calibration_and_option_space,u)>B_calibration_and_option_space
(s_validation_state,s_calibration_and_option_space)>A_goal_progress
(s_validation_state,s_calibration_and_option_space)>A_calibration_signal
(s_validation_state,s_calibration_and_option_space)>A_experiment_breadth
A_goal_progress>o_goal_progress
A_calibration_signal>o_calibration_signal
A_experiment_breadth>o_experiment_breadth
C_goal_progress>o_goal_progress
C_calibration_signal>o_calibration_signal
C_experiment_breadth>o_experiment_breadth
B_validation_state>s_validation_state
B_calibration_and_option_space>s_calibration_and_option_space

## InitialParameterization
# Factored observation likelihoods A_<modality>[outcome, state_factor0, state_factor1, ...];
# every outcome distribution over axis 0 sums to 1 for each factor-state combination.
# Situation-specific mechanism: Simulation searches the option space from off-target states, live audits keep simulated environments calibrated, small live pilots validate promising candidates under customer exposure limits, and scaling a validated move records the decision while calibration drift pulls it back toward testing or simulation.
# Authored illustrative priors, not fitted or estimated numbers; all probability vectors sum to one by construction.
# o_goal_progress levels: 0=prediction_reality_gap; 1=promising_unconfirmed_lift; 2=validated_goal_progress
#   representative columns: state(0, 0) -> (0.5238,0.4062,0.07); state(2, 3) -> (0.0723,0.2161,0.7116)
A_goal_progress={
 ((0.5238,0.4973,0.4641,0.4376),(0.2825,0.2601,0.2284,0.2087),(0.1146,0.1021,0.0815,0.0723)),
 ((0.4062,0.4262,0.4396,0.458),(0.4815,0.4899,0.4754,0.48),(0.2538,0.2501,0.2206,0.2161)),
 ((0.07,0.0765,0.0963,0.1044),(0.236,0.25,0.2962,0.3113),(0.6316,0.6478,0.6979,0.7116))
}
# o_calibration_signal levels: 0=sim_live_divergence; 1=calibrated_prediction
#   representative columns: state(0, 0) -> (0.88,0.12); state(2, 3) -> (0.13,0.87)
A_calibration_signal={
 ((0.88,0.83,0.28,0.23),(0.78,0.73,0.18,0.13),(0.78,0.73,0.18,0.13)),
 ((0.12,0.17,0.72,0.77),(0.22,0.27,0.82,0.87),(0.22,0.27,0.82,0.87))
}
# o_experiment_breadth levels: 0=few_options_tried; 1=broad_option_exploration
#   representative columns: state(0, 0) -> (0.86,0.14); state(2, 3) -> (0.2,0.8)
A_experiment_breadth={
 ((0.86,0.26,0.8,0.2),(0.76,0.16,0.7,0.1),(0.86,0.26,0.8,0.2)),
 ((0.14,0.74,0.2,0.8),(0.24,0.84,0.3,0.9),(0.14,0.74,0.2,0.8))
}

# Factor transition tensors B_<factor>: action slices outer, rows next state, columns previous state;
# each previous-state column sums to 1 per action. Uncontrolled factors use one 2D block wrapped once.
# Action indices: u0=Simulate candidates; u1=Calibrate environment with live audit; u2=Run small live pilot; u3=Scale validated move with audit record
# s_validation_state levels: 0=off_target_uncalibrated; 1=promising_live_test; 2=validated_outcome
#   action 0 (Simulate candidates): prev0->(0.28,0.6,0.12) prev1->(0.2,0.5,0.3) prev2->(0.14,0.44,0.42)
#   action 1 (Calibrate environment with live audit): prev0->(0.46,0.4,0.14) prev1->(0.12,0.48,0.4) prev2->(0.06,0.26,0.68)
#   action 2 (Run small live pilot): prev0->(0.58,0.32,0.1) prev1->(0.08,0.32,0.6) prev2->(0.1,0.44,0.46)
#   action 3 (Scale validated move with audit record): prev0->(0.72,0.2,0.08) prev1->(0.2,0.4,0.4) prev2->(0.1,0.28,0.62)
B_validation_state={
 ((0.28,0.2,0.14),(0.6,0.5,0.44),(0.12,0.3,0.42)),
 ((0.46,0.12,0.06),(0.4,0.48,0.26),(0.14,0.4,0.68)),
 ((0.58,0.08,0.1),(0.32,0.32,0.44),(0.1,0.6,0.46)),
 ((0.72,0.2,0.1),(0.2,0.4,0.28),(0.08,0.4,0.62))
}
# s_calibration_and_option_space levels: 0=miscalibrated_familiar; 1=miscalibrated_unexplored; 2=calibrated_familiar; 3=calibrated_unexplored
#   action 0 (Simulate candidates): prev0->(0.1924,0.5476,0.0676,0.1924) prev1->(0.1036,0.6364,0.0364,0.2236) prev2->(0.0624,0.1776,0.1976,0.5624) prev3->(0.0336,0.2064,0.1064,0.6536)
#   action 1 (Calibrate environment with live audit): prev0->(0.1872,0.0528,0.5928,0.1672) prev1->(0.048,0.192,0.152,0.608) prev2->(0.039,0.011,0.741,0.209) prev3->(0.01,0.04,0.19,0.76)
#   action 2 (Run small live pilot): prev0->(0.3672,0.1728,0.3128,0.1472) prev1->(0.0972,0.4428,0.0828,0.3772) prev2->(0.0952,0.0448,0.5848,0.2752) prev3->(0.0252,0.1148,0.1548,0.7052)
#   action 3 (Scale validated move with audit record): prev0->(0.5472,0.1728,0.2128,0.0672) prev1->(0.1152,0.6048,0.0448,0.2352) prev2->(0.0912,0.0288,0.6688,0.2112) prev3->(0.0192,0.1008,0.1408,0.7392)
B_calibration_and_option_space={
 ((0.1924,0.1036,0.0624,0.0336),(0.5476,0.6364,0.1776,0.2064),(0.0676,0.0364,0.1976,0.1064),(0.1924,0.2236,0.5624,0.6536)),
 ((0.1872,0.048,0.039,0.01),(0.0528,0.192,0.011,0.04),(0.5928,0.152,0.741,0.19),(0.1672,0.608,0.209,0.76)),
 ((0.3672,0.0972,0.0952,0.0252),(0.1728,0.4428,0.0448,0.1148),(0.3128,0.0828,0.5848,0.1548),(0.1472,0.3772,0.2752,0.7052)),
 ((0.5472,0.1152,0.0912,0.0192),(0.1728,0.6048,0.0288,0.1008),(0.2128,0.0448,0.6688,0.1408),(0.0672,0.2352,0.2112,0.7392))
}

# Log-preferences C_<modality>[outcome], factor priors D_<factor>[level], habit E[action].
C_goal_progress={(-2.1,-0.25,2.35)}  # ordered prediction_reality_gap < promising_unconfirmed_lift < validated_goal_progress
C_calibration_signal={(-0.15,0.35)}  # ordered sim_live_divergence < calibrated_prediction
C_experiment_breadth={(-0.1,0.22)}  # ordered few_options_tried < broad_option_exploration
D_validation_state={(0.48,0.35,0.17)}  # levels: off_target_uncalibrated, promising_live_test, validated_outcome
D_calibration_and_option_space={(0.4224,0.2176,0.2376,0.1224)}  # levels: miscalibrated_familiar, miscalibrated_unexplored, calibrated_familiar, calibrated_unexplored
E={(0.3,0.12,0.26,0.32)}  # habit over actions: Simulate candidates, Calibrate environment with live audit, Run small live pilot, Scale validated move with audit record

## Equations
# Factored categorical POMDP over 2 state factors (s_validation_state, s_calibration_and_option_space) and 3 observation modalities:
#   P(o_goal_progress, o_calibration_signal, o_experiment_breadth | s_validation_state, s_calibration_and_option_space) = A_goal_progress[o_goal_progress|s_validation_state, s_calibration_and_option_space] * A_calibration_signal[o_calibration_signal|s_validation_state, s_calibration_and_option_space] * A_experiment_breadth[o_experiment_breadth|s_validation_state, s_calibration_and_option_space]
#   P(s_validation_state', s_calibration_and_option_space' | s_validation_state, s_calibration_and_option_space, u) = B_validation_state[s_validation_state'|s_validation_state,u] * B_calibration_and_option_space[s_calibration_and_option_space'|s_calibration_and_option_space,u]
#   C(o_goal_progress, o_calibration_signal, o_experiment_breadth) = C_goal_progress[o_goal_progress] + C_calibration_signal[o_calibration_signal] + C_experiment_breadth[o_experiment_breadth]
# Joint belief q(s_t) is a distribution over the Cartesian product of the state factors; factor transitions are conditionally independent given action u.
# Prediction: q(s'|u) = prod_f B_f q(s_f), q(o|u) = prod_m A_m over predicted joint state; Bayesian belief update multiplies observation likelihoods across modalities and renormalizes.
# Expected utility EU(u) = sum_o q(o|u) C(o); state information gain IG(u) = I(S';O) under the predictive joint; neg-EFE(u) = EU(u) + IG(u); policy q(u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Mechanism for this situation: Simulation searches the option space from off-target states, live audits keep simulated environments calibrated, small live pilots validate promising candidates under customer exposure limits, and scaling a validated move records the decision while calibration drift pulls it back toward testing or simulation.
# Exact t=0/t=1 worked decompositions and rollout traces are generated from these committed matrices in evidence, not hand-copied here.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_validation_state=HiddenStateFactor0
s_calibration_and_option_space=HiddenStateFactor1
o_goal_progress=ObservationModality0
o_calibration_signal=ObservationModality1
o_experiment_breadth=ObservationModality2
u=Action
A_goal_progress=LikelihoodMatrixModality0
A_calibration_signal=LikelihoodMatrixModality1
A_experiment_breadth=LikelihoodMatrixModality2
B_validation_state=TransitionMatrixFactor0
B_calibration_and_option_space=TransitionMatrixFactor1
C_goal_progress=PreferenceModality0
C_calibration_signal=PreferenceModality1
C_experiment_breadth=PreferenceModality2
D_validation_state=PriorFactor0
D_calibration_and_option_space=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 12
num_actions: 4
num_factors: 2
num_modalities: 3
num_control_factors: 1
b_tensor_order_validation_state: action_next_state_previous_state
b_tensor_order_calibration_and_option_space: action_next_state_previous_state
num_hidden_states_validation_state: 3
num_hidden_states_calibration_and_option_space: 4
num_obs_goal_progress: 3
num_obs_calibration_signal: 2
num_obs_experiment_breadth: 2
num_timesteps: 12
gamma: 16.0

## Footer
Goal-to-Experiment Business Loop v6 - GNN representation of a16z Big Ideas 2027 idea M07. v6.0.0 architecture pass: custom factored categorical POMDP with multiple state factors, observation modalities, and actions; illustrative, not an empirical forecast.

## Signature
pending
