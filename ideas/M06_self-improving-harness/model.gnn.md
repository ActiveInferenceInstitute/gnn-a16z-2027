## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Self-Improving Harness

## ModelAnnotation
Executing with a fixed-logic harness locks in stagnation at low maturity and harvests compounding reliability at high maturity, capturing failures builds regression tests, capturing successes builds reusable methods, and eval-gated adoption converts an eval-gated harness into compounding improvement while risking regression when evals are stale. Hidden state is factored into 2 factors: s_harness_maturity (3) = ['fixed_logic_app', 'eval_gated_harness', 'compounding_intelligence'] tracking whether the application is fixed logic, an eval-gated harness, or a compounding system.; s_eval_and_method_asset (4) = ['thin_evals_ad_hoc', 'thin_evals_reusable', 'live_evals_ad_hoc', 'live_evals_reusable'] tracking combined eval-asset and reusable-method maturity.. Observations have 3 modalities: o_workflow_outcome (3) = ['repeated_failure', 'eval_gated_improvement', 'compounding_improvement'] (Noisy workflow result where manual patches mimic learning and selective gains mimic compounding.); o_eval_gate_signal (2) = ['eval_stale_or_overfit', 'live_eval_set_passes'] (Whether a live eval set validates candidate harness changes.); o_cost_latency_signal (2) = ['cost_latency_high', 'cost_per_task_falling'] (Whether accuracy, speed, and cost per completed task improve.). Actions are: u0 Execute current harness: Complete the workflow with the existing harness without changing it.; u1 Capture failures as regression tests: Turn repeated failures into new regression tests and evals.; u2 Capture successes as reusable methods: Turn successful workflow traces into reusable methods and skills.; u3 Eval-gate and adopt change: Test a proposed harness change against the live eval set and adopt only if it passes.. Preferences sum modality log-preferences, priors factorize across state factors, and the habit prior is non-uniform. This is an illustrative factored categorical POMDP with 12 joint states and 12 joint observations, not an empirical forecast.

## StateSpaceBlock
s_harness_maturity[3,1,type=float]
s_eval_and_method_asset[4,1,type=float]
o_workflow_outcome[3,1,type=int]
o_eval_gate_signal[2,1,type=int]
o_cost_latency_signal[2,1,type=int]
u[4,1,type=int]
A_workflow_outcome[3,3,4,type=float]
A_eval_gate_signal[2,3,4,type=float]
A_cost_latency_signal[2,3,4,type=float]
B_harness_maturity[4,3,3,type=float]
B_eval_and_method_asset[4,4,4,type=float]
C_workflow_outcome[3,type=float]
C_eval_gate_signal[2,type=float]
C_cost_latency_signal[2,type=float]
D_harness_maturity[3,type=float]
D_eval_and_method_asset[4,type=float]
E[4,type=float]

## Connections
D_harness_maturity>s_harness_maturity
D_eval_and_method_asset>s_eval_and_method_asset
(s_harness_maturity,u)>B_harness_maturity
(s_eval_and_method_asset,u)>B_eval_and_method_asset
(s_harness_maturity,s_eval_and_method_asset)>A_workflow_outcome
(s_harness_maturity,s_eval_and_method_asset)>A_eval_gate_signal
(s_harness_maturity,s_eval_and_method_asset)>A_cost_latency_signal
A_workflow_outcome>o_workflow_outcome
A_eval_gate_signal>o_eval_gate_signal
A_cost_latency_signal>o_cost_latency_signal
C_workflow_outcome>o_workflow_outcome
C_eval_gate_signal>o_eval_gate_signal
C_cost_latency_signal>o_cost_latency_signal
B_harness_maturity>s_harness_maturity
B_eval_and_method_asset>s_eval_and_method_asset

## InitialParameterization
# Factored observation likelihoods A_<modality>[outcome, state_factor0, state_factor1, ...];
# every outcome distribution over axis 0 sums to 1 for each factor-state combination.
# Situation-specific mechanism: Executing with a fixed-logic harness locks in stagnation at low maturity and harvests compounding reliability at high maturity, capturing failures builds regression tests, capturing successes builds reusable methods, and eval-gated adoption converts an eval-gated harness into compounding improvement while risking regression when evals are stale.
# Authored illustrative priors, not fitted or estimated numbers; all probability vectors sum to one by construction.
# o_workflow_outcome levels: 0=repeated_failure; 1=eval_gated_improvement; 2=compounding_improvement
#   representative columns: state(0, 0) -> (0.6549,0.2753,0.0698); state(2, 3) -> (0.0647,0.1808,0.7545)
A_workflow_outcome={
 ((0.6549,0.625,0.5981,0.5648),(0.1732,0.1509,0.1327,0.1138),(0.1123,0.0934,0.0787,0.0647)),
 ((0.2753,0.2904,0.301,0.3141),(0.4577,0.4405,0.4196,0.3979),(0.2373,0.2183,0.1991,0.1808)),
 ((0.0698,0.0846,0.1009,0.1211),(0.3691,0.4086,0.4477,0.4883),(0.6504,0.6883,0.7222,0.7545))
}
# o_eval_gate_signal levels: 0=eval_stale_or_overfit; 1=live_eval_set_passes
#   representative columns: state(0, 0) -> (0.88,0.12); state(2, 3) -> (0.14,0.86)
A_eval_gate_signal={
 ((0.88,0.82,0.3,0.24),(0.78,0.72,0.2,0.14),(0.78,0.72,0.2,0.14)),
 ((0.12,0.18,0.7,0.76),(0.22,0.28,0.8,0.86),(0.22,0.28,0.8,0.86))
}
# o_cost_latency_signal levels: 0=cost_latency_high; 1=cost_per_task_falling
#   representative columns: state(0, 0) -> (0.86,0.14); state(2, 3) -> (0.26,0.74)
A_cost_latency_signal={
 ((0.86,0.74,0.78,0.66),(0.66,0.54,0.58,0.46),(0.46,0.34,0.38,0.26)),
 ((0.14,0.26,0.22,0.34),(0.34,0.46,0.42,0.54),(0.54,0.66,0.62,0.74))
}

# Factor transition tensors B_<factor>: action slices outer, rows next state, columns previous state;
# each previous-state column sums to 1 per action. Uncontrolled factors use one 2D block wrapped once.
# Action indices: u0=Execute current harness; u1=Capture failures as regression tests; u2=Capture successes as reusable methods; u3=Eval-gate and adopt change
# s_harness_maturity levels: 0=fixed_logic_app; 1=eval_gated_harness; 2=compounding_intelligence
#   action 0 (Execute current harness): prev0->(0.8,0.14,0.06) prev1->(0.14,0.58,0.28) prev2->(0.06,0.28,0.66)
#   action 1 (Capture failures as regression tests): prev0->(0.34,0.56,0.1) prev1->(0.08,0.54,0.38) prev2->(0.08,0.4,0.52)
#   action 2 (Capture successes as reusable methods): prev0->(0.4,0.5,0.1) prev1->(0.1,0.52,0.38) prev2->(0.06,0.34,0.6)
#   action 3 (Eval-gate and adopt change): prev0->(0.76,0.18,0.06) prev1->(0.06,0.3,0.64) prev2->(0.14,0.44,0.42)
B_harness_maturity={
 ((0.8,0.14,0.06),(0.14,0.58,0.28),(0.06,0.28,0.66)),
 ((0.34,0.08,0.08),(0.56,0.54,0.4),(0.1,0.38,0.52)),
 ((0.4,0.1,0.06),(0.5,0.52,0.34),(0.1,0.38,0.6)),
 ((0.76,0.06,0.14),(0.18,0.3,0.44),(0.06,0.64,0.42))
}
# s_eval_and_method_asset levels: 0=thin_evals_ad_hoc; 1=thin_evals_reusable; 2=live_evals_ad_hoc; 3=live_evals_reusable
#   action 0 (Execute current harness): prev0->(0.792,0.088,0.108,0.012) prev1->(0.1056,0.7744,0.0144,0.1056) prev2->(0.144,0.016,0.756,0.084) prev3->(0.0192,0.1408,0.1008,0.7392)
#   action 1 (Capture failures as regression tests): prev0->(0.228,0.072,0.532,0.168) prev1->(0.042,0.258,0.098,0.602) prev2->(0.0608,0.0192,0.6992,0.2208) prev3->(0.0112,0.0688,0.1288,0.7912)
#   action 2 (Capture successes as reusable methods): prev0->(0.2184,0.5616,0.0616,0.1584) prev1->(0.0468,0.7332,0.0132,0.2068) prev2->(0.0336,0.0864,0.2464,0.6336) prev3->(0.0072,0.1128,0.0528,0.8272)
#   action 3 (Eval-gate and adopt change): prev0->(0.656,0.144,0.164,0.036) prev1->(0.08,0.72,0.02,0.18) prev2->(0.1148,0.0252,0.7052,0.1548) prev3->(0.014,0.126,0.086,0.774)
B_eval_and_method_asset={
 ((0.792,0.1056,0.144,0.0192),(0.088,0.7744,0.016,0.1408),(0.108,0.0144,0.756,0.1008),(0.012,0.1056,0.084,0.7392)),
 ((0.228,0.042,0.0608,0.0112),(0.072,0.258,0.0192,0.0688),(0.532,0.098,0.6992,0.1288),(0.168,0.602,0.2208,0.7912)),
 ((0.2184,0.0468,0.0336,0.0072),(0.5616,0.7332,0.0864,0.1128),(0.0616,0.0132,0.2464,0.0528),(0.1584,0.2068,0.6336,0.8272)),
 ((0.656,0.08,0.1148,0.014),(0.144,0.72,0.0252,0.126),(0.164,0.02,0.7052,0.086),(0.036,0.18,0.1548,0.774))
}

# Log-preferences C_<modality>[outcome], factor priors D_<factor>[level], habit E[action].
C_workflow_outcome={(-1.7,0.05,1.65)}  # ordered repeated_failure < eval_gated_improvement < compounding_improvement
C_eval_gate_signal={(-0.12,0.38)}  # ordered eval_stale_or_overfit < live_eval_set_passes
C_cost_latency_signal={(-0.15,0.34)}  # ordered cost_latency_high < cost_per_task_falling
D_harness_maturity={(0.42,0.36,0.22)}  # levels: fixed_logic_app, eval_gated_harness, compounding_intelligence
D_eval_and_method_asset={(0.476,0.204,0.224,0.096)}  # levels: thin_evals_ad_hoc, thin_evals_reusable, live_evals_ad_hoc, live_evals_reusable
E={(0.34,0.2,0.18,0.28)}  # habit over actions: Execute current harness, Capture failures as regression tests, Capture successes as reusable methods, Eval-gate and adopt change

## Equations
# Factored categorical POMDP over 2 state factors (s_harness_maturity, s_eval_and_method_asset) and 3 observation modalities:
#   P(o_workflow_outcome, o_eval_gate_signal, o_cost_latency_signal | s_harness_maturity, s_eval_and_method_asset) = A_workflow_outcome[o_workflow_outcome|s_harness_maturity, s_eval_and_method_asset] * A_eval_gate_signal[o_eval_gate_signal|s_harness_maturity, s_eval_and_method_asset] * A_cost_latency_signal[o_cost_latency_signal|s_harness_maturity, s_eval_and_method_asset]
#   P(s_harness_maturity', s_eval_and_method_asset' | s_harness_maturity, s_eval_and_method_asset, u) = B_harness_maturity[s_harness_maturity'|s_harness_maturity,u] * B_eval_and_method_asset[s_eval_and_method_asset'|s_eval_and_method_asset,u]
#   C(o_workflow_outcome, o_eval_gate_signal, o_cost_latency_signal) = C_workflow_outcome[o_workflow_outcome] + C_eval_gate_signal[o_eval_gate_signal] + C_cost_latency_signal[o_cost_latency_signal]
# Joint belief q(s_t) is a distribution over the Cartesian product of the state factors; factor transitions are conditionally independent given action u.
# Prediction: q(s'|u) = prod_f B_f q(s_f), q(o|u) = prod_m A_m over predicted joint state; Bayesian belief update multiplies observation likelihoods across modalities and renormalizes.
# Expected utility EU(u) = sum_o q(o|u) C(o); state information gain IG(u) = I(S';O) under the predictive joint; neg-EFE(u) = EU(u) + IG(u); policy q(u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Mechanism for this situation: Executing with a fixed-logic harness locks in stagnation at low maturity and harvests compounding reliability at high maturity, capturing failures builds regression tests, capturing successes builds reusable methods, and eval-gated adoption converts an eval-gated harness into compounding improvement while risking regression when evals are stale.
# Exact t=0/t=1 worked decompositions and rollout traces are generated from these committed matrices in evidence, not hand-copied here.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon=20

## ActInfOntologyAnnotation
s_harness_maturity=HiddenStateFactor0
s_eval_and_method_asset=HiddenStateFactor1
o_workflow_outcome=ObservationModality0
o_eval_gate_signal=ObservationModality1
o_cost_latency_signal=ObservationModality2
u=Action
A_workflow_outcome=LikelihoodMatrixModality0
A_eval_gate_signal=LikelihoodMatrixModality1
A_cost_latency_signal=LikelihoodMatrixModality2
B_harness_maturity=TransitionMatrixFactor0
B_eval_and_method_asset=TransitionMatrixFactor1
C_workflow_outcome=PreferenceModality0
C_eval_gate_signal=PreferenceModality1
C_cost_latency_signal=PreferenceModality2
D_harness_maturity=PriorFactor0
D_eval_and_method_asset=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 12
num_actions: 4
num_factors: 2
num_modalities: 3
num_control_factors: 1
b_tensor_order_harness_maturity: action_next_state_previous_state
b_tensor_order_eval_and_method_asset: action_next_state_previous_state
num_hidden_states_harness_maturity: 3
num_hidden_states_eval_and_method_asset: 4
num_obs_workflow_outcome: 3
num_obs_eval_gate_signal: 2
num_obs_cost_latency_signal: 2
num_timesteps: 20
gamma: 16.0

## Footer
Self-Improving Harness v6 - GNN representation of a16z Big Ideas 2027 idea M06. v6.0.0 architecture pass: custom factored categorical POMDP with multiple state factors, observation modalities, and actions; illustrative, not an empirical forecast.

## Signature
pending
