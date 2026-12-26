# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

This is a custom factored categorical POMDP of the physical-AI thesis in "The physical AI revolution": a hospital operations leader routes hands-on care tasks using two state factors (s_automation size 3: human_only, partial_ai, scaled_ai; s_task_context size 4 combining routine or high-acuity tasks with thin or adequate oversight) and two observation modalities (o_staffing size 3 and o_delivery size 2). Action u chooses among keeping tasks human-only, piloting partial physical AI, and scaling across tasks; A_staffing and A_delivery encode asymmetric operational confusions, while B_automation and B_task_context encode inertia, pilot stalls, spillovers, reversals, and exception dynamics. C_staffing=(-1.6, 0.05, 1.25) and C_delivery=(-0.7, 1.05) rank relieved staffing with verified care gain highest, D starts mostly human-only with constrained task context, and E=(0.45, 0.33, 0.22) encodes status-quo bias. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_automation[3,1,type=float]
s_task_context[4,1,type=float]
o_staffing[3,1,type=int]
o_delivery[2,1,type=int]
u[3,1,type=int]
A_staffing[3, 3, 4,type=float]
A_delivery[2, 3, 4,type=float]
B_automation[3,3,3,type=float]
B_task_context[3,4,4,type=float]
C_staffing[3,type=float]
C_delivery[2,type=float]
D_automation[3,type=float]
D_task_context[4,type=float]
E[3,type=float]

## Connections

D_automation>s_automation
D_task_context>s_task_context
(s_automation,u)>B_automation
(s_task_context,u)>B_task_context
(s_automation,s_task_context)>A_staffing
A_staffing>o_staffing
C_staffing>o_staffing
(s_automation,s_task_context)>A_delivery
A_delivery>o_delivery
C_delivery>o_delivery
B_automation>s_automation
B_task_context>s_task_context

## InitialParameterization

# A matrices encode noisy staffing and care-value readouts across automation posture and task context: vendor pilots and scheduling gains can mimic partial value or relief, while thin oversight and high-acuity exceptions make automated tasks look strained; B matrices encode human-only inertia, pilot-purgatory stalls, scaling backfire, and oversight spillover. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_staffing rows are o_staffing outcomes ['severe_shortage', 'stretched_staffing', 'relieved_staffing']; columns are (s_automation, s_task_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [human_only: 0,0->severe_shortage 0.62; 0,1->severe_shortage 0.62; 0,2->severe_shortage 0.67; 0,3->severe_shortage 0.67] [partial_ai: 1,0->stretched_staffing 0.5; 1,1->stretched_staffing 0.54; 1,2->stretched_staffing 0.5; 1,3->stretched_staffing 0.54] [scaled_ai: 2,0->relieved_staffing 0.64; 2,1->relieved_staffing 0.72; 2,2->relieved_staffing 0.59; 2,3->relieved_staffing 0.67]
# A_delivery rows are o_delivery outcomes ['unproven_or_pilot', 'verified_care_gain']; columns are (s_automation, s_task_context) in declaration order; each column sums to 1.
#   modal outcome by state combo: [human_only: 0,0->unproven_or_pilot 0.88; 0,1->unproven_or_pilot 0.88; 0,2->unproven_or_pilot 0.88; 0,3->unproven_or_pilot 0.88] [partial_ai: 1,0->unproven_or_pilot 0.58; 1,1->verified_care_gain 0.62; 1,2->unproven_or_pilot 0.68; 1,3->verified_care_gain 0.52] [scaled_ai: 2,0->verified_care_gain 0.68; 2,1->verified_care_gain 0.88; 2,2->verified_care_gain 0.58; 2,3->verified_care_gain 0.78]
# B_automation rows are next s_automation levels ['human_only', 'partial_ai', 'scaled_ai'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Keep human-only: human_only->human_only 0.86; partial_ai->human_only 0.64; scaled_ai->human_only 0.48
#   u1 Pilot partial physical AI: human_only->partial_ai 0.72; partial_ai->partial_ai 0.66; scaled_ai->scaled_ai 0.58
#   u2 Scale across tasks: human_only->human_only 0.56; partial_ai->scaled_ai 0.74; scaled_ai->scaled_ai 0.6
# B_task_context rows are next s_task_context levels ['routine_with_thin_oversight', 'routine_with_adequate_oversight', 'high_acuity_with_thin_oversight', 'high_acuity_with_adequate_oversight'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Keep human-only: routine_with_thin_oversight->routine_with_thin_oversight 0.648; routine_with_adequate_oversight->routine_with_adequate_oversight 0.54; high_acuity_with_thin_oversight->high_acuity_with_thin_oversight 0.6336; high_acuity_with_adequate_oversight->high_acuity_with_adequate_oversight 0.528
#   u1 Pilot partial physical AI: routine_with_thin_oversight->routine_with_adequate_oversight 0.4756; routine_with_adequate_oversight->routine_with_adequate_oversight 0.6232; high_acuity_with_thin_oversight->high_acuity_with_adequate_oversight 0.464; high_acuity_with_adequate_oversight->high_acuity_with_adequate_oversight 0.608
#   u2 Scale across tasks: routine_with_thin_oversight->routine_with_thin_oversight 0.5304; routine_with_adequate_oversight->routine_with_thin_oversight 0.4216; high_acuity_with_thin_oversight->high_acuity_with_thin_oversight 0.5148; high_acuity_with_adequate_oversight->high_acuity_with_thin_oversight 0.4092
# C_staffing over ['severe_shortage', 'stretched_staffing', 'relieved_staffing']: {(-1.6, 0.05, 1.25)}
# C_delivery over ['unproven_or_pilot', 'verified_care_gain']: {(-0.7, 1.05)}
# D_automation over ['human_only', 'partial_ai', 'scaled_ai']: {(0.62, 0.26, 0.12)}
# D_task_context over ['routine_with_thin_oversight', 'routine_with_adequate_oversight', 'high_acuity_with_thin_oversight', 'high_acuity_with_adequate_oversight']: {(0.319, 0.261, 0.231, 0.189)}
# E over actions Keep human-only, Pilot partial physical AI, Scale across tasks: {(0.45, 0.33, 0.22)}

A_staffing={
  ((0.6200, 0.6200, 0.6700, 0.6700), (0.3200, 0.2000, 0.3700, 0.2500), (0.1600, 0.0400, 0.2100, 0.0900)),
  ((0.2800, 0.2800, 0.2800, 0.2800), (0.5000, 0.5400, 0.5000, 0.5400), (0.2000, 0.2400, 0.2000, 0.2400)),
  ((0.1000, 0.1000, 0.0500, 0.0500), (0.1800, 0.2600, 0.1300, 0.2100), (0.6400, 0.7200, 0.5900, 0.6700))
}

A_delivery={
  ((0.8800, 0.8800, 0.8800, 0.8800), (0.5800, 0.3800, 0.6800, 0.4800), (0.3200, 0.1200, 0.4200, 0.2200)),
  ((0.1200, 0.1200, 0.1200, 0.1200), (0.4200, 0.6200, 0.3200, 0.5200), (0.6800, 0.8800, 0.5800, 0.7800))
}

B_automation={
  ((0.8600, 0.6400, 0.4800), (0.1000, 0.2600, 0.3400), (0.0400, 0.1000, 0.1800)),
  ((0.1400, 0.1000, 0.1000), (0.7200, 0.6600, 0.3200), (0.1400, 0.2400, 0.5800)),
  ((0.5600, 0.0600, 0.1200), (0.2800, 0.2000, 0.2800), (0.1600, 0.7400, 0.6000))
}

B_task_context={
  ((0.6480, 0.3600, 0.0864, 0.0480), (0.2520, 0.5400, 0.0336, 0.0720), (0.0720, 0.0400, 0.6336, 0.3520), (0.0280, 0.0600, 0.2464, 0.5280)),
  ((0.3444, 0.1968, 0.0840, 0.0480), (0.4756, 0.6232, 0.1160, 0.1520), (0.0756, 0.0432, 0.3360, 0.1920), (0.1044, 0.1368, 0.4640, 0.6080)),
  ((0.5304, 0.4216, 0.2652, 0.2108), (0.1496, 0.2584, 0.0748, 0.1292), (0.2496, 0.1984, 0.5148, 0.4092), (0.0704, 0.1216, 0.1452, 0.2508))
}

C_staffing={(-1.6000, 0.0500, 1.2500)}
C_delivery={(-0.7000, 1.0500)}
D_automation={(0.6200, 0.2600, 0.1200)}
D_task_context={(0.3190, 0.2610, 0.2310, 0.1890)}
E={(0.4500, 0.3300, 0.2200)}

## Equations

# Factored categorical POMDP for Hospital Physical-AI Task Router (idea M17):
# Joint hidden state s = (s_automation, s_task_context) with 12 joint states; joint observation o = (o_staffing, o_delivery) with 6 joint observations.
# Observation likelihood: P(o | s) = A_staffing[o_staffing | s_automation, s_task_context] * A_delivery[o_delivery | s_automation, s_task_context] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_automation[s_automation' | s_automation, u] * B_task_context[s_task_context' | s_task_context, u].
# Preference: C(o) = C_staffing[o_staffing] + C_delivery[o_delivery]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.45, 0.33, 0.22)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards movement toward relieved staffing with verified care gain; epistemic value rewards actions whose outcomes separate automation posture and task/oversight context. u0 preserves staffing bottlenecks, u1 converts human_only toward partial_ai with supervision gains and stall risk, and u2 converts partial_ai toward scaled_ai but risks backfire and task-context degradation when oversight is thin or acuity high.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M17.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_automation=HiddenStateFactor0
s_task_context=HiddenStateFactor1
o_staffing=ObservationModality0
o_delivery=ObservationModality1
u=Action
A_staffing=LikelihoodMatrixModality0
A_delivery=LikelihoodMatrixModality1
B_automation=TransitionMatrixFactor0
B_task_context=TransitionMatrixFactor1
C_staffing=PreferenceModality0
C_delivery=PreferenceModality1
D_automation=PriorFactor0
D_task_context=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_automation: action_next_state_previous_state
b_tensor_order_task_context: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Hospital Physical-AI Task Router v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
