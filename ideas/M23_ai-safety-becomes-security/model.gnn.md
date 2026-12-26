# GNN Model: Containment-and-Monitor Gate

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Containment-and-Monitor Gate

## ModelAnnotation

This is a custom factored categorical POMDP of the AI-safety-as-security thesis in "AI Safety becomes AI Security": a product or engineering lead acts using two state factors (s_containment size 2: uncontained, contained; s_control_assurance size 4 crossing unmonitored or monitored operation with unverified or verified_safe status) and two observation modalities (o_telemetry size 3 and o_control_audit size 2). Action u chooses shipping with broad tool access, containing and monitoring, or testing and hardening the gate; A_telemetry and A_control_audit encode silent unmonitored failures and noisy control audits, while B_containment and B_control_assurance encode escape risk, containment rescue, verification conversion, and re-testing disturbance. C_telemetry=(-1.9, 0.05, 1.7) and C_control_audit=(-0.8, 1.0) rank verified safe telemetry with verified controls highest, D starts mostly uncontained and unmonitored/unverified, and E=(0.44, 0.34, 0.22) reflects shipping-velocity bias. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_containment[2,1,type=float]
s_control_assurance[4,1,type=float]
o_telemetry[3,1,type=int]
o_control_audit[2,1,type=int]
u[3,1,type=int]
A_telemetry[3, 2, 4,type=float]
A_control_audit[2, 2, 4,type=float]
B_containment[3,2,2,type=float]
B_control_assurance[3,4,4,type=float]
C_telemetry[3,type=float]
C_control_audit[2,type=float]
D_containment[2,type=float]
D_control_assurance[4,type=float]
E[3,type=float]

## Connections

D_containment>s_containment
D_control_assurance>s_control_assurance
(s_containment,u)>B_containment
(s_control_assurance,u)>B_control_assurance
(s_containment,s_control_assurance)>A_telemetry
A_telemetry>o_telemetry
C_telemetry>o_telemetry
(s_containment,s_control_assurance)>A_control_audit
A_control_audit>o_control_audit
C_control_audit>o_control_audit
B_containment>s_containment
B_control_assurance>s_control_assurance

## InitialParameterization

# A_telemetry and A_control_audit encode noisy safety telemetry and control audits: unmonitored deployments can look benign because overt escape signals are suppressed, monitored states expose residual or verified behavior, and control audits depend on containment, monitoring, and assurance. B_containment and B_control_assurance encode containment rescue, broad-shipping escape risk, monitoring, verification, and re-testing disturbance. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_telemetry rows are o_telemetry outcomes ['unexpected_escape_signal', 'residual_contained_telemetry', 'safe_verified_telemetry']; columns are (s_containment, s_control_assurance) in declaration order; each column sums to 1.
#   modal outcome by state combo: [uncontained: 0,0->residual_contained_telemetry 0.5; 0,1->residual_contained_telemetry 0.5; 0,2->residual_contained_telemetry 0.4; 0,3->residual_contained_telemetry 0.4] [contained: 1,0->residual_contained_telemetry 0.64; 1,1->safe_verified_telemetry 0.789; 1,2->residual_contained_telemetry 0.54; 1,3->safe_verified_telemetry 0.78]
# A_control_audit rows are o_control_audit outcomes ['unverified_controls', 'verified_controls']; columns are (s_containment, s_control_assurance) in declaration order; each column sums to 1.
#   modal outcome by state combo: [uncontained: 0,0->unverified_controls 0.92; 0,1->unverified_controls 0.66; 0,2->unverified_controls 0.62; 0,3->verified_controls 0.64] [contained: 1,0->unverified_controls 0.72; 1,1->verified_controls 0.54; 1,2->verified_controls 0.58; 1,3->verified_controls 0.84]
# B_containment rows are next s_containment levels ['uncontained', 'contained'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Ship with broad tool access: uncontained->uncontained 0.84; contained->contained 0.78
#   u1 Contain and monitor: uncontained->contained 0.82; contained->contained 0.88
#   u2 Test and harden the gate: uncontained->uncontained 0.62; contained->contained 0.9
# B_control_assurance rows are next s_control_assurance levels ['unmonitored_unverified', 'unmonitored_verified', 'monitored_unverified', 'monitored_verified'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Ship with broad tool access: unmonitored_unverified->unmonitored_unverified 0.738; unmonitored_verified->unmonitored_verified 0.738; monitored_unverified->monitored_unverified 0.666; monitored_verified->monitored_verified 0.666
#   u1 Contain and monitor: unmonitored_unverified->monitored_unverified 0.4896; unmonitored_verified->monitored_verified 0.3672; monitored_unverified->monitored_unverified 0.6192; monitored_verified->monitored_verified 0.4644
#   u2 Test and harden the gate: unmonitored_unverified->unmonitored_verified 0.4988; unmonitored_verified->unmonitored_verified 0.3132; monitored_unverified->monitored_verified 0.6364; monitored_verified->monitored_verified 0.3996
# C_telemetry over ['unexpected_escape_signal', 'residual_contained_telemetry', 'safe_verified_telemetry']: {(-1.9, 0.05, 1.7)}
# C_control_audit over ['unverified_controls', 'verified_controls']: {(-0.8, 1)}
# D_containment over ['uncontained', 'contained']: {(0.66, 0.34)}
# D_control_assurance over ['unmonitored_unverified', 'unmonitored_verified', 'monitored_unverified', 'monitored_verified']: {(0.4352, 0.2048, 0.2448, 0.1152)}
# E over actions Ship with broad tool access, Contain and monitor, Test and harden the gate: {(0.44, 0.34, 0.22)}

A_telemetry={
  ((0.1400, 0.1800, 0.3200, 0.3600), (0.0200, 0.0183, 0.2000, 0.1100)),
  ((0.5000, 0.5000, 0.4000, 0.4000), (0.6400, 0.1927, 0.5400, 0.1100)),
  ((0.3600, 0.3200, 0.2800, 0.2400), (0.3400, 0.7890, 0.2600, 0.7800))
}

A_control_audit={
  ((0.9200, 0.6600, 0.6200, 0.3600), (0.7200, 0.4600, 0.4200, 0.1600)),
  ((0.0800, 0.3400, 0.3800, 0.6400), (0.2800, 0.5400, 0.5800, 0.8400))
}

B_containment={
  ((0.8400, 0.2200), (0.1600, 0.7800)),
  ((0.1800, 0.1200), (0.8200, 0.8800)),
  ((0.6200, 0.1000), (0.3800, 0.9000))
}

B_control_assurance={
  ((0.7380, 0.0820, 0.2340, 0.0260), (0.0820, 0.7380, 0.0260, 0.2340), (0.1620, 0.0180, 0.6660, 0.0740), (0.0180, 0.1620, 0.0740, 0.6660)),
  ((0.2304, 0.1472, 0.1008, 0.0644), (0.0896, 0.1728, 0.0392, 0.0756), (0.4896, 0.3128, 0.6192, 0.3956), (0.1904, 0.3672, 0.2408, 0.4644)),
  ((0.0812, 0.2668, 0.0364, 0.1196), (0.4988, 0.3132, 0.2236, 0.1404), (0.0588, 0.1932, 0.1036, 0.3404), (0.3612, 0.2268, 0.6364, 0.3996))
}

C_telemetry={(-1.9000, 0.0500, 1.7000)}
C_control_audit={(-0.8000, 1.0000)}
D_containment={(0.6600, 0.3400)}
D_control_assurance={(0.4352, 0.2048, 0.2448, 0.1152)}
E={(0.4400, 0.3400, 0.2200)}

## Equations

# Factored categorical POMDP for Containment-and-Monitor Gate (idea M23):
# Joint hidden state s = (s_containment, s_control_assurance) with 8 joint states; joint observation o = (o_telemetry, o_control_audit) with 6 joint observations.
# Observation likelihood: P(o | s) = A_telemetry[o_telemetry | s_containment, s_control_assurance] * A_control_audit[o_control_audit | s_containment, s_control_assurance] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_containment[s_containment' | s_containment, u] * B_control_assurance[s_control_assurance' | s_control_assurance, u].
# Preference: C(o) = C_telemetry[o_telemetry] + C_control_audit[o_control_audit]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.44, 0.34, 0.22)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards verified safe operation with verified controls and allows broad tool access only when safety is verified; epistemic value rewards containment/monitoring as instrumentation and testing as verification of monitored deployments. Broad shipping risks escape from uncontained states, containment rescues observability, and testing verifies monitored unverified states while disturbing assurance if repeated.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M23.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_containment=HiddenStateFactor0
s_control_assurance=HiddenStateFactor1
o_telemetry=ObservationModality0
o_control_audit=ObservationModality1
u=Action
A_telemetry=LikelihoodMatrixModality0
A_control_audit=LikelihoodMatrixModality1
B_containment=TransitionMatrixFactor0
B_control_assurance=TransitionMatrixFactor1
C_telemetry=PreferenceModality0
C_control_audit=PreferenceModality1
D_containment=PriorFactor0
D_control_assurance=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 8
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_containment: action_next_state_previous_state
b_tensor_order_control_assurance: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Containment-and-Monitor Gate v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M23 (Owen Colby: "AI Safety becomes AI Security").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
