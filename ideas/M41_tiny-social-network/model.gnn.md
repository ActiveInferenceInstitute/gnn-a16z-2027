## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Tiny-Network Trust Filter

## ModelAnnotation
A person or tiny-network social product decides how to broadcast, scroll the global feed, share in a tiny circle, or build shared-history plans. The model is an illustrative factored categorical POMDP with exactly two state factors: s_tie_context (Tie context, size 3: stranger_broadcast/ambiguous_acquaintance/trusted_circle) and s_sender_intent (Sender intent, size 2: algorithmic_or_unknown/personally_accountable), giving 6 joint states. Two observation modalities separate o_signal_value (Signal value readout, size 3: attention_noise/useful_information/decisive_trusted_signal) and o_provenance_clue (Provenance clue, size 2: opaque_polished/identifiable_human_choice). One control factor chooses among 4 actions (u0 Expand reach and broadcast, u1 Scroll the global feed, u2 Send tiny-circle recommendation, u3 Build shared-history plan); preference is C_signal_value=(-1.7, 0.5, 2.5) ranks decisive_trusted_signal over useful_information over attention_noise; C_provenance_clue=(-0.1, 0.3) mildly prefers identifiable_human_choice over opaque_polished. Prior is D_tie_context=(0.13, 0.86, 0.01) concentrates on the ambiguous acquaintance middle left by years of reach rewards; D_sender_intent=(0.64, 0.36) starts mostly algorithmic/unknown, making joint prior concentrate on noisy acquaintance/opaque content. Habit is E=(0.36, 0.34, 0.20, 0.10) reflects broadcast and global-feed habits, with much lower habit for tiny-circle sharing or building shared-history plans. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_tie_context[3,1,type=float]
s_sender_intent[2,1,type=float]
o_signal_value[3,1,type=int]
o_provenance_clue[2,1,type=int]
u[4,1,type=int]
A_signal_value[3,3,2,type=float]
A_provenance_clue[2,3,2,type=float]
B_tie_context[4,3,3,type=float]
B_sender_intent[4,2,2,type=float]
C_signal_value[3,type=float]
C_provenance_clue[2,type=float]
D_tie_context[3,type=float]
D_sender_intent[2,type=float]
E[4,type=float]

## Connections
D_tie_context>s_tie_context
B_tie_context>s_tie_context
(s_tie_context,u)>B_tie_context
D_sender_intent>s_sender_intent
B_sender_intent>s_sender_intent
(s_sender_intent,u)>B_sender_intent
(s_tie_context,s_sender_intent)>A_signal_value
A_signal_value>o_signal_value
C_signal_value>o_signal_value
(s_tie_context,s_sender_intent)>A_provenance_clue
A_provenance_clue>o_provenance_clue
C_provenance_clue>o_provenance_clue

## InitialParameterization
# s_tie_context: levels ['stranger_broadcast', 'ambiguous_acquaintance', 'trusted_circle'] — Relationship context behind content: stranger/broadcast global context, sprawling ambiguous acquaintance middle, or a few close friends who know taste, history, and humor.
# s_sender_intent: levels ['algorithmic_or_unknown', 'personally_accountable'] — Whether content comes from an unknown/algorithmic or impersonal source versus a personally chosen, accountable human sender whose identity supplies context.
# o_signal_value: levels ['attention_noise', 'useful_information', 'decisive_trusted_signal'] — How valuable content is: attention-grabbing noise, useful information such as a stranger recommendation, or a decisive trusted signal that settles plans.
# o_provenance_clue: levels ['opaque_polished', 'identifiable_human_choice'] — Whether the content looks like opaque polished/algorithmic output or bears clues of identifiable human choice and personal accountability.
# A_signal_value: P(o_signal_value | s_tie_context,s_sender_intent); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_signal_value={((0.18,0.10),(0.68,0.55),(0.12,0.02)),((0.74,0.80),(0.28,0.39),(0.44,0.13)),((0.08,0.10),(0.04,0.06),(0.44,0.85))}
# A_provenance_clue: P(o_provenance_clue | s_tie_context,s_sender_intent); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_provenance_clue={((0.86,0.44),(0.80,0.34),(0.54,0.08)),((0.14,0.56),(0.20,0.66),(0.46,0.92))}
# B_tie_context: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_tie_context={((0.68,0.36,0.50),(0.24,0.56,0.42),(0.08,0.08,0.08)),((0.54,0.84,0.24),(0.38,0.14,0.56),(0.08,0.02,0.20)),((0.86,0.60,0.16),(0.12,0.30,0.46),(0.02,0.10,0.38)),((0.84,0.62,0.14),(0.13,0.32,0.44),(0.03,0.06,0.42))}
# B_sender_intent: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_sender_intent={((0.78,0.50),(0.22,0.50)),((0.86,0.52),(0.14,0.48)),((0.84,0.32),(0.16,0.68)),((0.72,0.34),(0.28,0.66))}
# C_signal_value: log-preferences over o_signal_value outcomes.
C_signal_value={(-1.70,0.50,2.50)}
# C_provenance_clue: log-preferences over o_provenance_clue outcomes.
C_provenance_clue={(-0.10,0.30)}
# D_tie_context: prior over s_tie_context levels; sums to 1.
D_tie_context={(0.13,0.86,0.01)}
# D_sender_intent: prior over s_sender_intent levels; sums to 1.
D_sender_intent={(0.64,0.36)}
# E: habit prior over actions u0..u3; sums to 1.
E={(0.36,0.34,0.20,0.10)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_signal_value, o_provenance_clue | s_tie_context, s_sender_intent) = A_signal_value[o | s] * A_provenance_clue[o | s]
# P(s_tie_context', s_sender_intent' | s_tie_context, s_sender_intent, u) = B_tie_context[u] * B_sender_intent[u]
# Joint preference C(o) = C_signal_value[o_signal_value] + C_provenance_clue[o_provenance_clue]; joint prior D = D_tie_context x D_sender_intent.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.36, 0.34, 0.20, 0.10) reflects broadcast and global-feed habits, with much lower habit for tiny-circle sharing or building shared-history plans. encoded numerically above.
# Mechanism: B_tie_context (size 3): broadcast u0 holds stranger 0.68 from stranger and keeps acquaintance 0.56 while rupturing trusted to stranger 0.50/acquaintance 0.42; scroll u1 escapes acquaintance strongly to stranger 0.84 (acquaintance 0.14, trusted 0.02) while keeping stranger 0.54; tiny-circle u2 is ignored from strangers (stays 0.86), falls flat from acquaintances (stranger 0.60/acquaintance 0.30/trusted 0.10), and sustains trusted only 0.38; shared-history u3 is weak outside trust but sustains trusted 0.42 with drift acquaintance 0.44. B_sender_intent (size 2): broadcast/scroll mostly keep unknown/algorithmic senders, while tiny-circle and shared-history raise accountable intent from acquaintances/trusted (0.68/0.66 from accountable) but cold from unknown (0.16/0.28).

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_tie_context=HiddenStateFactor0
s_sender_intent=HiddenStateFactor1
o_signal_value=ObservationModality0
o_provenance_clue=ObservationModality1
u=Action
A_signal_value=LikelihoodMatrixModality0
A_provenance_clue=LikelihoodMatrixModality1
B_tie_context=TransitionMatrixFactor0
B_sender_intent=TransitionMatrixFactor1
C_signal_value=PreferenceModality0
C_provenance_clue=PreferenceModality1
D_tie_context=PriorFactor0
D_sender_intent=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_tie_context: action_next_state_previous_state
b_tensor_order_sender_intent: action_next_state_previous_state
num_hidden_states_tie_context: 3
num_hidden_states_sender_intent: 2
num_obs_signal_value: 3
num_obs_provenance_clue: 2
num_timesteps: 12
gamma: 16.0

## Footer
Tiny-Network Trust Filter v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M41 (Joshua Lu: "The rise of the tiny social network").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
