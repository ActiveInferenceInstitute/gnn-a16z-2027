## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Taste-Details Craft Loop

## ModelAnnotation
An illustrative AI-assisted maker pushes, carves, and ships a draft toward crafted personal work. The model is an illustrative factored categorical POMDP with exactly two state factors: s_draft_stage (Draft stage, size 3: default_register/details_in_progress/crafted_finish) and s_taste_signature (Taste signature, size 2: generic_machine_register/personal_discernment), giving 6 joint states. Two observation modalities separate o_craft_readout (Craft readout, size 3: slop_signal/iteration_signal/finished_craft_signal) and o_tell_clue (Tell clue, size 2: machine_tell_or_sameness/quirks_and_discernment). One control factor chooses among 3 actions (u0 Accept and ship current draft, u1 Push model out of default, u2 Carve and finish details); preference is C_craft_readout=(-2.1, 0.3, 2.5) ranks finished_craft_signal over iteration_signal over slop_signal; C_tell_clue=(-1.1, 1.5) ranks quirks_and_discernment over machine_tell_or_sameness. Prior is D_draft_stage=(0.62, 0.26, 0.12) starts mostly in the default register because AI-assisted making begins with the model's averaged-out voice; D_taste_signature=(0.58, 0.42) starts mostly generic, making joint prior concentrate on default/generic slop. Habit is E=(0.46, 0.30, 0.24) carries the easy vibe-coding habit of accepting and shipping current drafts over pushing or carving. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_draft_stage[3,1,type=float]
s_taste_signature[2,1,type=float]
o_craft_readout[3,1,type=int]
o_tell_clue[2,1,type=int]
u[3,1,type=int]
A_craft_readout[3,3,2,type=float]
A_tell_clue[2,3,2,type=float]
B_draft_stage[3,3,3,type=float]
B_taste_signature[3,2,2,type=float]
C_craft_readout[3,type=float]
C_tell_clue[2,type=float]
D_draft_stage[3,type=float]
D_taste_signature[2,type=float]
E[3,type=float]

## Connections
D_draft_stage>s_draft_stage
B_draft_stage>s_draft_stage
(s_draft_stage,u)>B_draft_stage
D_taste_signature>s_taste_signature
B_taste_signature>s_taste_signature
(s_taste_signature,u)>B_taste_signature
(s_draft_stage,s_taste_signature)>A_craft_readout
A_craft_readout>o_craft_readout
C_craft_readout>o_craft_readout
(s_draft_stage,s_taste_signature)>A_tell_clue
A_tell_clue>o_tell_clue
C_tell_clue>o_tell_clue

## InitialParameterization
# s_draft_stage: levels ['default_register', 'details_in_progress', 'crafted_finish'] — Where a draft sits in the craft loop: averaged-out default AI register, details being pushed and carved, or lapidary crafted finish.
# s_taste_signature: levels ['generic_machine_register', 'personal_discernment'] — Whether the work still carries generic machine-register sameness or discernible personal quirks, careful choices, and taste.
# o_craft_readout: levels ['slop_signal', 'iteration_signal', 'finished_craft_signal'] — Observed draft quality readout: slop/machine tells, partial iteration, or finished craft that reads as tasteful and professional.
# o_tell_clue: levels ['machine_tell_or_sameness', 'quirks_and_discernment'] — Observed authorship clue: generic machine tell or aesthetic sameness versus personal quirks and discernible intentional choices.
# A_craft_readout: P(o_craft_readout | s_draft_stage,s_taste_signature); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_craft_readout={((0.72,0.56),(0.34,0.16),(0.16,0.02)),((0.22,0.28),(0.54,0.60),(0.36,0.12)),((0.06,0.16),(0.12,0.24),(0.48,0.86))}
# A_tell_clue: P(o_tell_clue | s_draft_stage,s_taste_signature); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_tell_clue={((0.86,0.60),(0.70,0.32),(0.52,0.08)),((0.14,0.40),(0.30,0.68),(0.48,0.92))}
# B_draft_stage: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_draft_stage={((0.78,0.42,0.24),(0.14,0.42,0.08),(0.08,0.16,0.68)),((0.36,0.32,0.14),(0.54,0.48,0.50),(0.10,0.20,0.36)),((0.66,0.12,0.16),(0.24,0.36,0.64),(0.10,0.52,0.20))}
# B_taste_signature: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_taste_signature={((0.78,0.34),(0.22,0.66)),((0.56,0.22),(0.44,0.78)),((0.46,0.16),(0.54,0.84))}
# C_craft_readout: log-preferences over o_craft_readout outcomes.
C_craft_readout={(-2.10,0.30,2.50)}
# C_tell_clue: log-preferences over o_tell_clue outcomes.
C_tell_clue={(-1.10,1.50)}
# D_draft_stage: prior over s_draft_stage levels; sums to 1.
D_draft_stage={(0.62,0.26,0.12)}
# D_taste_signature: prior over s_taste_signature levels; sums to 1.
D_taste_signature={(0.58,0.42)}
# E: habit prior over actions u0..u2; sums to 1.
E={(0.46,0.30,0.24)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_craft_readout, o_tell_clue | s_draft_stage, s_taste_signature) = A_craft_readout[o | s] * A_tell_clue[o | s]
# P(s_draft_stage', s_taste_signature' | s_draft_stage, s_taste_signature, u) = B_draft_stage[u] * B_taste_signature[u]
# Joint preference C(o) = C_craft_readout[o_craft_readout] + C_tell_clue[o_tell_clue]; joint prior D = D_draft_stage x D_taste_signature.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.46, 0.30, 0.24) carries the easy vibe-coding habit of accepting and shipping current drafts over pushing or carving. encoded numerically above.
# Mechanism: B_draft_stage (size 3): ship u0 locks default 0.78, freezes progress to slop 0.42 and ships crafted while starting next draft (crafted holds 0.68, next default 0.24); push u1 moves default to progress 0.54 but thrashes progress (progress 0.48, default 0.32) and over-pushes crafted (progress 0.50, crafted 0.36); carve u2 stalls default 0.66, converts progress to crafted 0.52 and over-carves crafted to progress 0.64. B_taste_signature (size 2): ship mostly preserves generic or dilutes personal (generic 0.78/0.34), push adds personal discernment from generic 0.44 and strengthens personal 0.78, carve adds personal 0.54 from generic and strengthens personal 0.84.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_draft_stage=HiddenStateFactor0
s_taste_signature=HiddenStateFactor1
o_craft_readout=ObservationModality0
o_tell_clue=ObservationModality1
u=Action
A_craft_readout=LikelihoodMatrixModality0
A_tell_clue=LikelihoodMatrixModality1
B_draft_stage=TransitionMatrixFactor0
B_taste_signature=TransitionMatrixFactor1
C_craft_readout=PreferenceModality0
C_tell_clue=PreferenceModality1
D_draft_stage=PriorFactor0
D_taste_signature=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_draft_stage: action_next_state_previous_state
b_tensor_order_taste_signature: action_next_state_previous_state
num_hidden_states_draft_stage: 3
num_hidden_states_taste_signature: 2
num_obs_craft_readout: 3
num_obs_tell_clue: 2
num_timesteps: 12
gamma: 16.0

## Footer
Taste-Details Craft Loop v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M45 (Robert Hackett: "We move from vibe-coding to vibe-crafting").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
