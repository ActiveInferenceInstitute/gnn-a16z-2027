## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Cost-Down Learning Curve

## ModelAnnotation
Pilot-and-simplify proves a learning rate and simplifies the design, committing volume moves cumulative output down the learning curve, verticalizing removes supplier rents, and premature automation locks in an unproven design; repeated pilots without committed volume erode scale. Hidden state is factored into 2 factors: s_cost_stage (3) = ['early_expensive', 'scaling_proven', 'mature_low_cost'] tracking program position on the cost-down learning curve.; s_scale_and_integration (4) = ['thin_outsourced', 'thin_integrated', 'committed_outsourced', 'committed_integrated'] tracking combined volume commitment and industrial integration state: thin or committed volume crossed with outsourced or integrated/automated production.. Observations have 3 modalities: o_cost_readout (3) = ['high_cost_pressure', 'ambiguous_decline', 'low_cost_equilibrium'] (Noisy unit-cost trajectory readout with ambiguous decline.); o_learning_signal (2) = ['noisy_unproven', 'measured_learning'] (Whether production experience yields a measurable learning rate.); o_supply_margin (2) = ['supplier_rent_paid', 'inhouse_margin_gain'] (Whether supplier rents or in-house integration drive margin.). Actions are: u0 Pilot and simplify: Run a small proof batch while questioning requirements and deleting/swapping parts.; u1 Commit volume: Place a large enough order for cumulative learning to cut cost.; u2 Verticalize supply: Bring key supplier steps in-house to remove supplier margins.; u3 Automate floor: Automate production steps once the design and volume base justify it.. Preferences sum modality log-preferences, priors factorize across state factors, and the habit prior is non-uniform. This is an illustrative factored categorical POMDP with 12 joint states and 12 joint observations, not an empirical forecast.

## StateSpaceBlock
s_cost_stage[3,1,type=float]
s_scale_and_integration[4,1,type=float]
o_cost_readout[3,1,type=int]
o_learning_signal[2,1,type=int]
o_supply_margin[2,1,type=int]
u[4,1,type=int]
A_cost_readout[3,3,4,type=float]
A_learning_signal[2,3,4,type=float]
A_supply_margin[2,3,4,type=float]
B_cost_stage[4,3,3,type=float]
B_scale_and_integration[4,4,4,type=float]
C_cost_readout[3,type=float]
C_learning_signal[2,type=float]
C_supply_margin[2,type=float]
D_cost_stage[3,type=float]
D_scale_and_integration[4,type=float]
E[4,type=float]

## Connections
D_cost_stage>s_cost_stage
D_scale_and_integration>s_scale_and_integration
(s_cost_stage,u)>B_cost_stage
(s_scale_and_integration,u)>B_scale_and_integration
(s_cost_stage,s_scale_and_integration)>A_cost_readout
(s_cost_stage,s_scale_and_integration)>A_learning_signal
(s_cost_stage,s_scale_and_integration)>A_supply_margin
A_cost_readout>o_cost_readout
A_learning_signal>o_learning_signal
A_supply_margin>o_supply_margin
C_cost_readout>o_cost_readout
C_learning_signal>o_learning_signal
C_supply_margin>o_supply_margin
B_cost_stage>s_cost_stage
B_scale_and_integration>s_scale_and_integration

## InitialParameterization
# Factored observation likelihoods A_<modality>[outcome, state_factor0, state_factor1, ...];
# every outcome distribution over axis 0 sums to 1 for each factor-state combination.
# Situation-specific mechanism: Pilot-and-simplify proves a learning rate and simplifies the design, committing volume moves cumulative output down the learning curve, verticalizing removes supplier rents, and premature automation locks in an unproven design; repeated pilots without committed volume erode scale.
# Authored illustrative priors, not fitted or estimated numbers; all probability vectors sum to one by construction.
# o_cost_readout levels: 0=high_cost_pressure; 1=ambiguous_decline; 2=low_cost_equilibrium
#   representative columns: state(0, 0) -> (0.7053,0.2499,0.0448); state(2, 3) -> (0.0406,0.1911,0.7683)
A_cost_readout={
 ((0.7053,0.6399,0.6108,0.5354),(0.3279,0.2605,0.2379,0.1817),(0.106,0.07,0.0633,0.0406)),
 ((0.2499,0.2912,0.3165,0.3562),(0.5087,0.5189,0.5396,0.5293),(0.2656,0.2251,0.2319,0.1911)),
 ((0.0448,0.0689,0.0727,0.1084),(0.1634,0.2206,0.2225,0.289),(0.6284,0.7049,0.7048,0.7683))
}
# o_learning_signal levels: 0=noisy_unproven; 1=measured_learning
#   representative columns: state(0, 0) -> (0.87,0.13); state(2, 3) -> (0.11,0.89)
A_learning_signal={
 ((0.87,0.79,0.73,0.65),(0.63,0.55,0.35,0.27),(0.49,0.41,0.19,0.11)),
 ((0.13,0.21,0.27,0.35),(0.37,0.45,0.65,0.73),(0.51,0.59,0.81,0.89))
}
# o_supply_margin levels: 0=supplier_rent_paid; 1=inhouse_margin_gain
#   representative columns: state(0, 0) -> (0.88,0.12); state(2, 3) -> (0.18,0.82)
A_supply_margin={
 ((0.88,0.3,0.83,0.25),(0.88,0.3,0.83,0.25),(0.81,0.23,0.76,0.18)),
 ((0.12,0.7,0.17,0.75),(0.12,0.7,0.17,0.75),(0.19,0.77,0.24,0.82))
}

# Factor transition tensors B_<factor>: action slices outer, rows next state, columns previous state;
# each previous-state column sums to 1 per action. Uncontrolled factors use one 2D block wrapped once.
# Action indices: u0=Pilot and simplify; u1=Commit volume; u2=Verticalize supply; u3=Automate floor
# s_cost_stage levels: 0=early_expensive; 1=scaling_proven; 2=mature_low_cost
#   action 0 (Pilot and simplify): prev0->(0.46,0.46,0.08) prev1->(0.18,0.56,0.26) prev2->(0.06,0.34,0.6)
#   action 1 (Commit volume): prev0->(0.62,0.3,0.08) prev1->(0.08,0.32,0.6) prev2->(0.05,0.2,0.75)
#   action 2 (Verticalize supply): prev0->(0.56,0.34,0.1) prev1->(0.12,0.42,0.46) prev2->(0.04,0.18,0.78)
#   action 3 (Automate floor): prev0->(0.74,0.2,0.06) prev1->(0.18,0.46,0.36) prev2->(0.04,0.14,0.82)
B_cost_stage={
 ((0.46,0.18,0.06),(0.46,0.56,0.34),(0.08,0.26,0.6)),
 ((0.62,0.08,0.05),(0.3,0.32,0.2),(0.08,0.6,0.75)),
 ((0.56,0.12,0.04),(0.34,0.42,0.18),(0.1,0.46,0.78)),
 ((0.74,0.18,0.04),(0.2,0.46,0.14),(0.06,0.36,0.82))
}
# s_scale_and_integration levels: 0=thin_outsourced; 1=thin_integrated; 2=committed_outsourced; 3=committed_integrated
#   action 0 (Pilot and simplify): prev0->(0.7708,0.0492,0.1692,0.0108) prev1->(0.082,0.738,0.018,0.162) prev2->(0.2632,0.0168,0.6768,0.0432) prev3->(0.028,0.252,0.072,0.648)
#   action 1 (Commit volume): prev0->(0.162,0.018,0.738,0.082) prev1->(0.0126,0.1674,0.0574,0.7626) prev2->(0.054,0.006,0.846,0.094) prev3->(0.0042,0.0558,0.0658,0.8742)
#   action 2 (Verticalize supply): prev0->(0.2322,0.6278,0.0378,0.1022) prev1->(0.043,0.817,0.007,0.133) prev2->(0.0324,0.0876,0.2376,0.6424) prev3->(0.006,0.114,0.044,0.836)
#   action 3 (Automate floor): prev0->(0.45,0.45,0.05,0.05) prev1->(0.108,0.792,0.012,0.088) prev2->(0.05,0.05,0.45,0.45) prev3->(0.012,0.088,0.108,0.792)
B_scale_and_integration={
 ((0.7708,0.082,0.2632,0.028),(0.0492,0.738,0.0168,0.252),(0.1692,0.018,0.6768,0.072),(0.0108,0.162,0.0432,0.648)),
 ((0.162,0.0126,0.054,0.0042),(0.018,0.1674,0.006,0.0558),(0.738,0.0574,0.846,0.0658),(0.082,0.7626,0.094,0.8742)),
 ((0.2322,0.043,0.0324,0.006),(0.6278,0.817,0.0876,0.114),(0.0378,0.007,0.2376,0.044),(0.1022,0.133,0.6424,0.836)),
 ((0.45,0.108,0.05,0.012),(0.45,0.792,0.05,0.088),(0.05,0.012,0.45,0.108),(0.05,0.088,0.45,0.792))
}

# Log-preferences C_<modality>[outcome], factor priors D_<factor>[level], habit E[action].
C_cost_readout={(-2.5,-0.15,2.25)}  # ordered high_cost_pressure < ambiguous_decline < low_cost_equilibrium
C_learning_signal={(-0.1,0.45)}  # ordered noisy_unproven < measured_learning
C_supply_margin={(-0.15,0.4)}  # ordered supplier_rent_paid < inhouse_margin_gain
D_cost_stage={(0.55,0.3,0.15)}  # levels: early_expensive, scaling_proven, mature_low_cost
D_scale_and_integration={(0.52,0.13,0.28,0.07)}  # levels: thin_outsourced, thin_integrated, committed_outsourced, committed_integrated
E={(0.28,0.34,0.2,0.18)}  # habit over actions: Pilot and simplify, Commit volume, Verticalize supply, Automate floor

## Equations
# Factored categorical POMDP over 2 state factors (s_cost_stage, s_scale_and_integration) and 3 observation modalities:
#   P(o_cost_readout, o_learning_signal, o_supply_margin | s_cost_stage, s_scale_and_integration) = A_cost_readout[o_cost_readout|s_cost_stage, s_scale_and_integration] * A_learning_signal[o_learning_signal|s_cost_stage, s_scale_and_integration] * A_supply_margin[o_supply_margin|s_cost_stage, s_scale_and_integration]
#   P(s_cost_stage', s_scale_and_integration' | s_cost_stage, s_scale_and_integration, u) = B_cost_stage[s_cost_stage'|s_cost_stage,u] * B_scale_and_integration[s_scale_and_integration'|s_scale_and_integration,u]
#   C(o_cost_readout, o_learning_signal, o_supply_margin) = C_cost_readout[o_cost_readout] + C_learning_signal[o_learning_signal] + C_supply_margin[o_supply_margin]
# Joint belief q(s_t) is a distribution over the Cartesian product of the state factors; factor transitions are conditionally independent given action u.
# Prediction: q(s'|u) = prod_f B_f q(s_f), q(o|u) = prod_m A_m over predicted joint state; Bayesian belief update multiplies observation likelihoods across modalities and renormalizes.
# Expected utility EU(u) = sum_o q(o|u) C(o); state information gain IG(u) = I(S';O) under the predictive joint; neg-EFE(u) = EU(u) + IG(u); policy q(u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Mechanism for this situation: Pilot-and-simplify proves a learning rate and simplifies the design, committing volume moves cumulative output down the learning curve, verticalizing removes supplier rents, and premature automation locks in an unproven design; repeated pilots without committed volume erode scale.
# Exact t=0/t=1 worked decompositions and rollout traces are generated from these committed matrices in evidence, not hand-copied here.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_cost_stage=HiddenStateFactor0
s_scale_and_integration=HiddenStateFactor1
o_cost_readout=ObservationModality0
o_learning_signal=ObservationModality1
o_supply_margin=ObservationModality2
u=Action
A_cost_readout=LikelihoodMatrixModality0
A_learning_signal=LikelihoodMatrixModality1
A_supply_margin=LikelihoodMatrixModality2
B_cost_stage=TransitionMatrixFactor0
B_scale_and_integration=TransitionMatrixFactor1
C_cost_readout=PreferenceModality0
C_learning_signal=PreferenceModality1
C_supply_margin=PreferenceModality2
D_cost_stage=PriorFactor0
D_scale_and_integration=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 12
num_actions: 4
num_factors: 2
num_modalities: 3
num_control_factors: 1
b_tensor_order_cost_stage: action_next_state_previous_state
b_tensor_order_scale_and_integration: action_next_state_previous_state
num_hidden_states_cost_stage: 3
num_hidden_states_scale_and_integration: 4
num_obs_cost_readout: 3
num_obs_learning_signal: 2
num_obs_supply_margin: 2
num_timesteps: 12
gamma: 16.0

## Footer
Cost-Down Learning Curve v6 - GNN representation of a16z Big Ideas 2027 idea M01. v6.0.0 architecture pass: custom factored categorical POMDP with multiple state factors, observation modalities, and actions; illustrative, not an empirical forecast.

## Signature
pending
