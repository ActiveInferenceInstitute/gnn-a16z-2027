## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Lab-to-Media Distribution Funnel

## ModelAnnotation
An illustrative research-media editor or platform lead chooses how to give research labs distribution access and cultivate relationships. The model is an illustrative factored categorical POMDP with exactly two state factors: s_access_stage (Access stage, size 3: unmediated_research/access_in_progress/distribution_access_realized) and s_lab_trust (Lab trust, size 2: cold_or_unengaged/warm_trusted_partner), giving 6 joint states. Two observation modalities separate o_demand_signal (Demand signal, size 3: weak_demand/early_engagement/strong_demand_proof) and o_lab_signal (Lab signal, size 2: lab_guarded_or_absent/lab_open_to_distribution). One control factor chooses among 4 actions (u0 Pitch labs directly, u1 Extend originals format, u2 Collaborate with MTS, u3 Cultivate spinout and talent access); preference is C_demand_signal=(-1.9, 0.5, 2.3) ranks strong_demand_proof over early_engagement over weak_demand; C_lab_signal=(-0.9, 1.4) ranks lab_open_to_distribution over lab_guarded_or_absent. Prior is D_access_stage=(0.60, 0.26, 0.14) starts mostly unmediated because labs need a platform; D_lab_trust=(0.64, 0.36) starts mostly cold/unengaged, making joint prior concentrate on unmediated cold labs. Habit is E=(0.28, 0.36, 0.20, 0.16) reflects media habits of originals-format packaging and direct pitches, with less habit for MTS collaboration and scouting access. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_access_stage[3,1,type=float]
s_lab_trust[2,1,type=float]
o_demand_signal[3,1,type=int]
o_lab_signal[2,1,type=int]
u[4,1,type=int]
A_demand_signal[3,3,2,type=float]
A_lab_signal[2,3,2,type=float]
B_access_stage[4,3,3,type=float]
B_lab_trust[4,2,2,type=float]
C_demand_signal[3,type=float]
C_lab_signal[2,type=float]
D_access_stage[3,type=float]
D_lab_trust[2,type=float]
E[4,type=float]

## Connections
D_access_stage>s_access_stage
B_access_stage>s_access_stage
(s_access_stage,u)>B_access_stage
D_lab_trust>s_lab_trust
B_lab_trust>s_lab_trust
(s_lab_trust,u)>B_lab_trust
(s_access_stage,s_lab_trust)>A_demand_signal
A_demand_signal>o_demand_signal
C_demand_signal>o_demand_signal
(s_access_stage,s_lab_trust)>A_lab_signal
A_lab_signal>o_lab_signal
C_lab_signal>o_lab_signal

## InitialParameterization
# s_access_stage: levels ['unmediated_research', 'access_in_progress', 'distribution_access_realized'] — Lab-to-media funnel stage: research without media distribution, engaged packaging in progress, or realized distribution access reaching an audience.
# s_lab_trust: levels ['cold_or_unengaged', 'warm_trusted_partner'] — Whether the lab relationship is cold/unengaged or a warm trusted partnership that yields exclusive access, spinout scouting, and talent relationships.
# o_demand_signal: levels ['weak_demand', 'early_engagement', 'strong_demand_proof'] — Audience demand readout for the lab's research media: weak demand, early engagement, or strong demand proof such as large viewership.
# o_lab_signal: levels ['lab_guarded_or_absent', 'lab_open_to_distribution'] — Observed lab disposition: guarded/absent or open to a media distribution platform.
# A_demand_signal: P(o_demand_signal | s_access_stage,s_lab_trust); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_demand_signal={((0.84,0.72),(0.52,0.34),(0.12,0.03)),((0.12,0.22),(0.42,0.54),(0.38,0.17)),((0.04,0.06),(0.06,0.12),(0.50,0.80))}
# A_lab_signal: P(o_lab_signal | s_access_stage,s_lab_trust); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_lab_signal={((0.82,0.46),(0.64,0.16),(0.44,0.06)),((0.18,0.54),(0.36,0.84),(0.56,0.94))}
# B_access_stage: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_access_stage={((0.34,0.16,0.14),(0.56,0.42,0.30),(0.10,0.42,0.56)),((0.62,0.14,0.16),(0.26,0.36,0.38),(0.12,0.50,0.46)),((0.48,0.16,0.10),(0.40,0.44,0.32),(0.12,0.40,0.58)),((0.58,0.18,0.08),(0.32,0.52,0.30),(0.10,0.30,0.62))}
# B_lab_trust: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_lab_trust={((0.52,0.14),(0.48,0.86)),((0.68,0.24),(0.32,0.76)),((0.60,0.18),(0.40,0.82)),((0.54,0.14),(0.46,0.86))}
# C_demand_signal: log-preferences over o_demand_signal outcomes.
C_demand_signal={(-1.90,0.50,2.30)}
# C_lab_signal: log-preferences over o_lab_signal outcomes.
C_lab_signal={(-0.90,1.40)}
# D_access_stage: prior over s_access_stage levels; sums to 1.
D_access_stage={(0.60,0.26,0.14)}
# D_lab_trust: prior over s_lab_trust levels; sums to 1.
D_lab_trust={(0.64,0.36)}
# E: habit prior over actions u0..u3; sums to 1.
E={(0.28,0.36,0.20,0.16)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_demand_signal, o_lab_signal | s_access_stage, s_lab_trust) = A_demand_signal[o | s] * A_lab_signal[o | s]
# P(s_access_stage', s_lab_trust' | s_access_stage, s_lab_trust, u) = B_access_stage[u] * B_lab_trust[u]
# Joint preference C(o) = C_demand_signal[o_demand_signal] + C_lab_signal[o_lab_signal]; joint prior D = D_access_stage x D_lab_trust.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.28, 0.36, 0.20, 0.16) reflects media habits of originals-format packaging and direct pitches, with less habit for MTS collaboration and scouting access. encoded numerically above.
# Mechanism: B_access_stage (size 3): direct pitch u0 moves unmediated to progress 0.56 and progress to realized 0.42; originals u1 stalls unmediated 0.62 but converts progress to realized 0.50 and saturates realized (holds 0.46); MTS u2 is slow from unmediated 0.48 but builds from progress 0.40 and sustains realized 0.58; cultivate scouting u3 is weak from unmediated 0.58 but supports progress 0.30 and sustains realized 0.62 with progress drift 0.30. B_lab_trust (size 2): direct pitch and scouting build warm trust strongest (0.48/0.46 from cold, 0.86 from warm), originals weakens cold trust (cold stays 0.68), and all actions preserve warm trust partly.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_access_stage=HiddenStateFactor0
s_lab_trust=HiddenStateFactor1
o_demand_signal=ObservationModality0
o_lab_signal=ObservationModality1
u=Action
A_demand_signal=LikelihoodMatrixModality0
A_lab_signal=LikelihoodMatrixModality1
B_access_stage=TransitionMatrixFactor0
B_lab_trust=TransitionMatrixFactor1
C_demand_signal=PreferenceModality0
C_lab_signal=PreferenceModality1
D_access_stage=PriorFactor0
D_lab_trust=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_access_stage: action_next_state_previous_state
b_tensor_order_lab_trust: action_next_state_previous_state
num_hidden_states_access_stage: 3
num_hidden_states_lab_trust: 2
num_obs_demand_signal: 3
num_obs_lab_signal: 2
num_timesteps: 12
gamma: 16.0

## Footer
Lab-to-Media Distribution Funnel v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M43 (Steven Xiao: "Research media as access").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
