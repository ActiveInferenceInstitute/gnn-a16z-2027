## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Media-Cycle Position Tracker

## ModelAnnotation
An illustrative media creator or programming lead positions a format through a media cycle. The model is an illustrative factored categorical POMDP with exactly two state factors: s_cycle_stage (Cycle stage, size 3: emerging_format/cycle_apex/democratized_renewed) and s_mythology_access (Mythology access, size 2: sacred_scarce_myth/democratized_familiar), giving 6 joint states. Two observation modalities separate o_cycle_signal (Cycle signal, size 3: novelty_signal/apex_saturation_signal/democratization_renewal_signal) and o_mythology_clue (Mythology clue, size 2: sacred_or_elite_cue/familiar_accessible_cue). One control factor chooses among 4 actions (u0 Ride current format, u1 Explain and democratize, u2 Recycle old format, u3 Pioneer next-cycle format); preference is C_cycle_signal=(-1.1, -2.0, 2.8) ranks democratization_renewal_signal highest, novelty_signal second, apex_saturation_signal worst; C_mythology_clue=(-0.7, 1.4) prefers familiar_accessible_cue, reflecting that getting old is good. Prior is D_cycle_stage=(0.14, 0.70, 0.16) places most mass on cycle_apex because the essay predicts 2027 is the apex; D_mythology_access=(0.40, 0.60) starts slightly more democratized/familiar than sacred, giving joint prior concentrated on apex/familiar states. Habit is E=(0.40, 0.24, 0.20, 0.16) favors riding and explaining the current format over recycling or pioneering, reflecting creator herd momentum. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_cycle_stage[3,1,type=float]
s_mythology_access[2,1,type=float]
o_cycle_signal[3,1,type=int]
o_mythology_clue[2,1,type=int]
u[4,1,type=int]
A_cycle_signal[3,3,2,type=float]
A_mythology_clue[2,3,2,type=float]
B_cycle_stage[4,3,3,type=float]
B_mythology_access[4,2,2,type=float]
C_cycle_signal[3,type=float]
C_mythology_clue[2,type=float]
D_cycle_stage[3,type=float]
D_mythology_access[2,type=float]
E[4,type=float]

## Connections
D_cycle_stage>s_cycle_stage
B_cycle_stage>s_cycle_stage
(s_cycle_stage,u)>B_cycle_stage
D_mythology_access>s_mythology_access
B_mythology_access>s_mythology_access
(s_mythology_access,u)>B_mythology_access
(s_cycle_stage,s_mythology_access)>A_cycle_signal
A_cycle_signal>o_cycle_signal
C_cycle_signal>o_cycle_signal
(s_cycle_stage,s_mythology_access)>A_mythology_clue
A_mythology_clue>o_mythology_clue
C_mythology_clue>o_mythology_clue

## InitialParameterization
# s_cycle_stage: levels ['emerging_format', 'cycle_apex', 'democratized_renewed'] — Position in the media cycle: an emerging scarce format, the saturated hackneyed apex, or democratized/renewed media where old forms feel new again.
# s_mythology_access: levels ['sacred_scarce_myth', 'democratized_familiar'] — Whether a format retains sacred/elite mythology or has had its mythologies killed by familiarity and democratization, making it accessible.
# o_cycle_signal: levels ['novelty_signal', 'apex_saturation_signal', 'democratization_renewal_signal'] — Observed cycle cue: scarcity/novelty, ubiquitous saturation/explainers, or democratized renewal and old-forms-as-new.
# o_mythology_clue: levels ['sacred_or_elite_cue', 'familiar_accessible_cue'] — Observed cultural-access cue: sacred/elite/ivory-tower aura versus familiar, accessible, democratized familiarity.
# A_cycle_signal: P(o_cycle_signal | s_cycle_stage,s_mythology_access); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_cycle_signal={((0.78,0.66),(0.10,0.06),(0.28,0.16)),((0.12,0.14),(0.80,0.84),(0.14,0.18)),((0.10,0.20),(0.10,0.10),(0.58,0.66))}
# A_mythology_clue: P(o_mythology_clue | s_cycle_stage,s_mythology_access); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_mythology_clue={((0.76,0.52),(0.54,0.20),(0.46,0.10)),((0.24,0.48),(0.46,0.80),(0.54,0.90))}
# B_cycle_stage: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_cycle_stage={((0.24,0.12,0.10),(0.64,0.78,0.56),(0.12,0.10,0.34)),((0.20,0.08,0.10),(0.50,0.28,0.50),(0.30,0.64,0.40)),((0.52,0.30,0.20),(0.24,0.42,0.18),(0.24,0.28,0.62)),((0.46,0.32,0.34),(0.26,0.36,0.16),(0.28,0.32,0.50))}
# B_mythology_access: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_mythology_access={((0.66,0.28),(0.34,0.72)),((0.28,0.12),(0.72,0.88)),((0.58,0.38),(0.42,0.62)),((0.50,0.46),(0.50,0.54))}
# C_cycle_signal: log-preferences over o_cycle_signal outcomes.
C_cycle_signal={(-1.10,-2.00,2.80)}
# C_mythology_clue: log-preferences over o_mythology_clue outcomes.
C_mythology_clue={(-0.70,1.40)}
# D_cycle_stage: prior over s_cycle_stage levels; sums to 1.
D_cycle_stage={(0.14,0.70,0.16)}
# D_mythology_access: prior over s_mythology_access levels; sums to 1.
D_mythology_access={(0.40,0.60)}
# E: habit prior over actions u0..u3; sums to 1.
E={(0.40,0.24,0.20,0.16)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_cycle_signal, o_mythology_clue | s_cycle_stage, s_mythology_access) = A_cycle_signal[o | s] * A_mythology_clue[o | s]
# P(s_cycle_stage', s_mythology_access' | s_cycle_stage, s_mythology_access, u) = B_cycle_stage[u] * B_mythology_access[u]
# Joint preference C(o) = C_cycle_signal[o_cycle_signal] + C_mythology_clue[o_mythology_clue]; joint prior D = D_cycle_stage x D_mythology_access.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.40, 0.24, 0.20, 0.16) favors riding and explaining the current format over recycling or pioneering, reflecting creator herd momentum. encoded numerically above.
# Mechanism: B_cycle_stage (size 3): ride u0 grows emerging to apex 0.64, locks apex 0.78 and re-saturates renewed to apex 0.56; explain u1 accelerates saturation from emerging 0.50, converts apex to renewal 0.64, and over-explains renewed back to saturation 0.50; recycle u2 sustains renewed 0.62 and pulls emerging/apex partly toward renewal 0.24/0.28; pioneer u3 sustains renewed 0.50 and seeds new emerging cycle 0.34 from renewed and 0.32 from apex. B_mythology_access (size 2): explaining democratizes strongly (rule/familiar holds 0.72 from sacred, 0.88 from familiar), riding preserves sacredness more (0.66), while recycling/pioneering partly re-enchant sacredness (0.42/0.50 from familiar).

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_cycle_stage=HiddenStateFactor0
s_mythology_access=HiddenStateFactor1
o_cycle_signal=ObservationModality0
o_mythology_clue=ObservationModality1
u=Action
A_cycle_signal=LikelihoodMatrixModality0
A_mythology_clue=LikelihoodMatrixModality1
B_cycle_stage=TransitionMatrixFactor0
B_mythology_access=TransitionMatrixFactor1
C_cycle_signal=PreferenceModality0
C_mythology_clue=PreferenceModality1
D_cycle_stage=PriorFactor0
D_mythology_access=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_cycle_stage: action_next_state_previous_state
b_tensor_order_mythology_access: action_next_state_previous_state
num_hidden_states_cycle_stage: 3
num_hidden_states_mythology_access: 2
num_obs_cycle_signal: 3
num_obs_mythology_clue: 2
num_timesteps: 12
gamma: 16.0

## Footer
Media-Cycle Position Tracker v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M44 (Elena Burger: "New media gets old (and that’s a good thing)").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
