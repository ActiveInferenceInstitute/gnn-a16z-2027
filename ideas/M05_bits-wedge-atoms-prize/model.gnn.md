## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Bits-to-Atoms Crossing

## ModelAnnotation
Deepening the vertical operating system strengthens distribution and control but stays sticky in a bits-only wedge; glasses and teleoperation create assisted deployment and frontline footage; a footage training pipeline and owned autonomous fleet convert assisted data into autonomous operations, while the external hardware stack is an uncontrolled maturity factor. Hidden state is factored into 2 factors: s_crossing_stage (3) = ['bits_only_wedge', 'assisted_atoms_deployment', 'owned_autonomous_operations'] tracking how far the vertical team has crossed from bits-only software into owned physical operations.; s_vertical_os_and_stack (4) = ['thin_os_fragile_stack', 'thin_os_catalog_stack', 'owned_os_fragile_stack', 'owned_os_catalog_stack'] tracking combined vertical operating-system strength and external catalog robotics-stack maturity (the vertical OS is action-conditioned; stack maturity persists as an exogenous component).. Observations have 3 modalities: o_field_readout (3) = ['bits_only_traction', 'partial_autonomy_footage', 'autonomous_physical_work'] (Noisy field readout where glasses footage still shows humans working and autonomy keeps edge-case teleop.); o_customer_trust (2) = ['low_vertical_trust', 'embedded_distribution_trust'] (Whether the team has embedded distribution and trust in the vertical.); o_stack_integration (2) = ['integration_burden_high', 'catalog_stack_ready'] (Whether off-the-shelf hardware and robot foundation models make deployment ready.). Actions are: u0 Deepen vertical OS: Strengthen ownership of order flow, parts, customer communication, and distribution.; u1 Deploy glasses and teleoperation: Ship AI glasses and teleoperated machines at partial autonomy to guide frontline workers.; u2 Build footage training pipeline: Turn every hour of glasses and teleoperation footage into robot training data.; u3 Deploy owned autonomous fleet: Commit to owned machines that perform physical work with software orchestration.. Preferences sum modality log-preferences, priors factorize across state factors, and the habit prior is non-uniform. This is an illustrative factored categorical POMDP with 12 joint states and 12 joint observations, not an empirical forecast.

## StateSpaceBlock
s_crossing_stage[3,1,type=float]
s_vertical_os_and_stack[4,1,type=float]
o_field_readout[3,1,type=int]
o_customer_trust[2,1,type=int]
o_stack_integration[2,1,type=int]
u[4,1,type=int]
A_field_readout[3,3,4,type=float]
A_customer_trust[2,3,4,type=float]
A_stack_integration[2,3,4,type=float]
B_crossing_stage[4,3,3,type=float]
B_vertical_os_and_stack[4,4,4,type=float]
C_field_readout[3,type=float]
C_customer_trust[2,type=float]
C_stack_integration[2,type=float]
D_crossing_stage[3,type=float]
D_vertical_os_and_stack[4,type=float]
E[4,type=float]

## Connections
D_crossing_stage>s_crossing_stage
D_vertical_os_and_stack>s_vertical_os_and_stack
(s_crossing_stage,u)>B_crossing_stage
(s_vertical_os_and_stack,u)>B_vertical_os_and_stack
(s_crossing_stage,s_vertical_os_and_stack)>A_field_readout
(s_crossing_stage,s_vertical_os_and_stack)>A_customer_trust
(s_crossing_stage,s_vertical_os_and_stack)>A_stack_integration
A_field_readout>o_field_readout
A_customer_trust>o_customer_trust
A_stack_integration>o_stack_integration
C_field_readout>o_field_readout
C_customer_trust>o_customer_trust
C_stack_integration>o_stack_integration
B_crossing_stage>s_crossing_stage
B_vertical_os_and_stack>s_vertical_os_and_stack

## InitialParameterization
# Factored observation likelihoods A_<modality>[outcome, state_factor0, state_factor1, ...];
# every outcome distribution over axis 0 sums to 1 for each factor-state combination.
# Situation-specific mechanism: Deepening the vertical operating system strengthens distribution and control but stays sticky in a bits-only wedge; glasses and teleoperation create assisted deployment and frontline footage; a footage training pipeline and owned autonomous fleet convert assisted data into autonomous operations, while the external hardware stack is an uncontrolled maturity factor.
# Authored illustrative priors, not fitted or estimated numbers; all probability vectors sum to one by construction.
# o_field_readout levels: 0=bits_only_traction; 1=partial_autonomy_footage; 2=autonomous_physical_work
#   representative columns: state(0, 0) -> (0.7392,0.218,0.0428); state(2, 3) -> (0.0461,0.2343,0.7196)
A_field_readout={
 ((0.7392,0.7039,0.6963,0.6566),(0.3032,0.2614,0.2551,0.2164),(0.0803,0.0619,0.0605,0.0461)),
 ((0.218,0.2388,0.2458,0.2667),(0.4798,0.4757,0.4832,0.4716),(0.2966,0.2631,0.2673,0.2343)),
 ((0.0428,0.0573,0.0579,0.0767),(0.217,0.2629,0.2617,0.312),(0.6231,0.675,0.6722,0.7196))
}
# o_customer_trust levels: 0=low_vertical_trust; 1=embedded_distribution_trust
#   representative columns: state(0, 0) -> (0.8,0.2); state(2, 3) -> (0.2,0.8)
A_customer_trust={
 ((0.8,0.76,0.38,0.34),(0.7,0.66,0.28,0.24),(0.66,0.62,0.24,0.2)),
 ((0.2,0.24,0.62,0.66),(0.3,0.34,0.72,0.76),(0.34,0.38,0.76,0.8))
}
# o_stack_integration levels: 0=integration_burden_high; 1=catalog_stack_ready
#   representative columns: state(0, 0) -> (0.9,0.1); state(2, 3) -> (0.14,0.86)
A_stack_integration={
 ((0.9,0.32,0.8,0.22),(0.84,0.26,0.74,0.16),(0.82,0.24,0.72,0.14)),
 ((0.1,0.68,0.2,0.78),(0.16,0.74,0.26,0.84),(0.18,0.76,0.28,0.86))
}

# Factor transition tensors B_<factor>: action slices outer, rows next state, columns previous state;
# each previous-state column sums to 1 per action. Uncontrolled factors use one 2D block wrapped once.
# Action indices: u0=Deepen vertical OS; u1=Deploy glasses and teleoperation; u2=Build footage training pipeline; u3=Deploy owned autonomous fleet
# s_crossing_stage levels: 0=bits_only_wedge; 1=assisted_atoms_deployment; 2=owned_autonomous_operations
#   action 0 (Deepen vertical OS): prev0->(0.8,0.16,0.04) prev1->(0.16,0.62,0.22) prev2->(0.04,0.2,0.76)
#   action 1 (Deploy glasses and teleoperation): prev0->(0.34,0.58,0.08) prev1->(0.08,0.44,0.48) prev2->(0.06,0.36,0.58)
#   action 2 (Build footage training pipeline): prev0->(0.42,0.48,0.1) prev1->(0.06,0.3,0.64) prev2->(0.04,0.2,0.76)
#   action 3 (Deploy owned autonomous fleet): prev0->(0.76,0.18,0.06) prev1->(0.06,0.32,0.62) prev2->(0.08,0.24,0.68)
B_crossing_stage={
 ((0.8,0.16,0.04),(0.16,0.62,0.2),(0.04,0.22,0.76)),
 ((0.34,0.08,0.06),(0.58,0.44,0.36),(0.08,0.48,0.58)),
 ((0.42,0.06,0.04),(0.48,0.3,0.2),(0.1,0.64,0.76)),
 ((0.76,0.06,0.08),(0.18,0.32,0.24),(0.06,0.62,0.68))
}
# s_vertical_os_and_stack levels: 0=thin_os_fragile_stack; 1=thin_os_catalog_stack; 2=owned_os_fragile_stack; 3=owned_os_catalog_stack
#   action 0 (Deepen vertical OS): prev0->(0.2924,0.0476,0.5676,0.0924) prev1->(0.0884,0.2516,0.1716,0.4884) prev2->(0.0688,0.0112,0.7912,0.1288) prev3->(0.0208,0.0592,0.2392,0.6808)
#   action 1 (Deploy glasses and teleoperation): prev0->(0.7224,0.1176,0.1376,0.0224) prev1->(0.2184,0.6216,0.0416,0.1184) prev2->(0.1204,0.0196,0.7396,0.1204) prev3->(0.0364,0.1036,0.2236,0.6364)
#   action 2 (Build footage training pipeline): prev0->(0.7052,0.1148,0.1548,0.0252) prev1->(0.2132,0.6068,0.0468,0.1332) prev2->(0.086,0.014,0.774,0.126) prev3->(0.026,0.074,0.234,0.666)
#   action 3 (Deploy owned autonomous fleet): prev0->(0.7568,0.1232,0.1032,0.0168) prev1->(0.2288,0.6512,0.0312,0.0888) prev2->(0.1376,0.0224,0.7224,0.1176) prev3->(0.0416,0.1184,0.2184,0.6216)
B_vertical_os_and_stack={
 ((0.2924,0.0884,0.0688,0.0208),(0.0476,0.2516,0.0112,0.0592),(0.5676,0.1716,0.7912,0.2392),(0.0924,0.4884,0.1288,0.6808)),
 ((0.7224,0.2184,0.1204,0.0364),(0.1176,0.6216,0.0196,0.1036),(0.1376,0.0416,0.7396,0.2236),(0.0224,0.1184,0.1204,0.6364)),
 ((0.7052,0.2132,0.086,0.026),(0.1148,0.6068,0.014,0.074),(0.1548,0.0468,0.774,0.234),(0.0252,0.1332,0.126,0.666)),
 ((0.7568,0.2288,0.1376,0.0416),(0.1232,0.6512,0.0224,0.1184),(0.1032,0.0312,0.7224,0.2184),(0.0168,0.0888,0.1176,0.6216))
}

# Log-preferences C_<modality>[outcome], factor priors D_<factor>[level], habit E[action].
C_field_readout={(-1.25,0.15,1.45)}  # ordered bits_only_traction < partial_autonomy_footage < autonomous_physical_work
C_customer_trust={(-0.15,0.35)}  # ordered low_vertical_trust < embedded_distribution_trust
C_stack_integration={(-0.2,0.3)}  # ordered integration_burden_high < catalog_stack_ready
D_crossing_stage={(0.64,0.26,0.1)}  # levels: bits_only_wedge, assisted_atoms_deployment, owned_autonomous_operations
D_vertical_os_and_stack={(0.4464,0.1736,0.2736,0.1064)}  # levels: thin_os_fragile_stack, thin_os_catalog_stack, owned_os_fragile_stack, owned_os_catalog_stack
E={(0.34,0.26,0.14,0.26)}  # habit over actions: Deepen vertical OS, Deploy glasses and teleoperation, Build footage training pipeline, Deploy owned autonomous fleet

## Equations
# Factored categorical POMDP over 2 state factors (s_crossing_stage, s_vertical_os_and_stack) and 3 observation modalities:
#   P(o_field_readout, o_customer_trust, o_stack_integration | s_crossing_stage, s_vertical_os_and_stack) = A_field_readout[o_field_readout|s_crossing_stage, s_vertical_os_and_stack] * A_customer_trust[o_customer_trust|s_crossing_stage, s_vertical_os_and_stack] * A_stack_integration[o_stack_integration|s_crossing_stage, s_vertical_os_and_stack]
#   P(s_crossing_stage', s_vertical_os_and_stack' | s_crossing_stage, s_vertical_os_and_stack, u) = B_crossing_stage[s_crossing_stage'|s_crossing_stage,u] * B_vertical_os_and_stack[s_vertical_os_and_stack'|s_vertical_os_and_stack,u]
#   C(o_field_readout, o_customer_trust, o_stack_integration) = C_field_readout[o_field_readout] + C_customer_trust[o_customer_trust] + C_stack_integration[o_stack_integration]
# Joint belief q(s_t) is a distribution over the Cartesian product of the state factors; factor transitions are conditionally independent given action u.
# Prediction: q(s'|u) = prod_f B_f q(s_f), q(o|u) = prod_m A_m over predicted joint state; Bayesian belief update multiplies observation likelihoods across modalities and renormalizes.
# Expected utility EU(u) = sum_o q(o|u) C(o); state information gain IG(u) = I(S';O) under the predictive joint; neg-EFE(u) = EU(u) + IG(u); policy q(u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Mechanism for this situation: Deepening the vertical operating system strengthens distribution and control but stays sticky in a bits-only wedge; glasses and teleoperation create assisted deployment and frontline footage; a footage training pipeline and owned autonomous fleet convert assisted data into autonomous operations, while the external hardware stack is an uncontrolled maturity factor.
# Exact t=0/t=1 worked decompositions and rollout traces are generated from these committed matrices in evidence, not hand-copied here.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon=18

## ActInfOntologyAnnotation
s_crossing_stage=HiddenStateFactor0
s_vertical_os_and_stack=HiddenStateFactor1
o_field_readout=ObservationModality0
o_customer_trust=ObservationModality1
o_stack_integration=ObservationModality2
u=Action
A_field_readout=LikelihoodMatrixModality0
A_customer_trust=LikelihoodMatrixModality1
A_stack_integration=LikelihoodMatrixModality2
B_crossing_stage=TransitionMatrixFactor0
B_vertical_os_and_stack=TransitionMatrixFactor1
C_field_readout=PreferenceModality0
C_customer_trust=PreferenceModality1
C_stack_integration=PreferenceModality2
D_crossing_stage=PriorFactor0
D_vertical_os_and_stack=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 12
num_actions: 4
num_factors: 2
num_modalities: 3
num_control_factors: 1
b_tensor_order_crossing_stage: action_next_state_previous_state
b_tensor_order_vertical_os_and_stack: action_next_state_previous_state
num_hidden_states_crossing_stage: 3
num_hidden_states_vertical_os_and_stack: 4
num_obs_field_readout: 3
num_obs_customer_trust: 2
num_obs_stack_integration: 2
num_timesteps: 18
gamma: 16.0

## Footer
Bits-to-Atoms Crossing v6 - GNN representation of a16z Big Ideas 2027 idea M05. v6.0.0 architecture pass: custom factored categorical POMDP with multiple state factors, observation modalities, and actions; illustrative, not an empirical forecast.

## Signature
pending
