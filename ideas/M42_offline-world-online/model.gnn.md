## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Conversational Offline Marketplace

## ModelAnnotation
An AI procurement agent acting for a customer decides how to onboard, contact, question, and coordinate offline vendors. The model is an illustrative factored categorical POMDP with exactly two state factors: s_supply_state (Supply state, size 3: unlisted_supply/conversational_quote/coordinated_purchase) and s_thread_health (Thread health, size 2: stalled_ghosting/responsive_thread), giving 6 joint states. Two observation modalities separate o_transaction_readout (Transaction readout, size 3: unlisted_or_stalled/quote_gathered/purchase_completed) and o_vendor_cue (Vendor cue, size 2: auto_reply_or_silence/prompt_vendor_confirmation). One control factor chooses among 4 actions (u0 Require formal onboarding, u1 Contact existing channels, u2 Clarify and compare quotes, u3 Coordinate purchase); preference is C_transaction_readout=(-1.7, 0.5, 2.2) ranks purchase_completed over quote_gathered over unlisted_or_stalled; C_vendor_cue=(-0.9, 1.3) prefers prompt_vendor_confirmation over auto_reply_or_silence. Prior is D_supply_state=(0.74, 0.20, 0.06) reflects an economy mostly unlisted and never onboarded; D_thread_health=(0.62, 0.38) starts mostly stalled/ghosted, making joint prior concentrate on unlisted/stalled supply. Habit is E=(0.34, 0.30, 0.20, 0.16) reflects habits of requiring onboarding and contacting existing channels, with lower habit for systematic quote clarification and final coordination. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_supply_state[3,1,type=float]
s_thread_health[2,1,type=float]
o_transaction_readout[3,1,type=int]
o_vendor_cue[2,1,type=int]
u[4,1,type=int]
A_transaction_readout[3,3,2,type=float]
A_vendor_cue[2,3,2,type=float]
B_supply_state[4,3,3,type=float]
B_thread_health[4,2,2,type=float]
C_transaction_readout[3,type=float]
C_vendor_cue[2,type=float]
D_supply_state[3,type=float]
D_thread_health[2,type=float]
E[4,type=float]

## Connections
D_supply_state>s_supply_state
B_supply_state>s_supply_state
(s_supply_state,u)>B_supply_state
D_thread_health>s_thread_health
B_thread_health>s_thread_health
(s_thread_health,u)>B_thread_health
(s_supply_state,s_thread_health)>A_transaction_readout
A_transaction_readout>o_transaction_readout
C_transaction_readout>o_transaction_readout
(s_supply_state,s_thread_health)>A_vendor_cue
A_vendor_cue>o_vendor_cue
C_vendor_cue>o_vendor_cue

## InitialParameterization
# s_supply_state: levels ['unlisted_supply', 'conversational_quote', 'coordinated_purchase'] — Offline transaction progress: unlisted supply whose prices/availability live in conversations, a conversational quote being clarified, or a coordinated purchase using the vendor's existing tools.
# s_thread_health: levels ['stalled_ghosting', 'responsive_thread'] — Whether the email/SMS/phone thread is stalled/ghosted or a responsive conversation with follow-up and vendor replies.
# o_transaction_readout: levels ['unlisted_or_stalled', 'quote_gathered', 'purchase_completed'] — Observed transaction outcome: unlisted or stalled response, quote and availability gathered, or purchase completed with an offline vendor.
# o_vendor_cue: levels ['auto_reply_or_silence', 'prompt_vendor_confirmation'] — Observed vendor signal: auto-reply/silence or prompt human-vendor confirmation indicating an engaged thread.
# A_transaction_readout: P(o_transaction_readout | s_supply_state,s_thread_health); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_transaction_readout={((0.86,0.64),(0.42,0.14),(0.20,0.02)),((0.12,0.30),(0.52,0.76),(0.38,0.20)),((0.02,0.06),(0.06,0.10),(0.42,0.78))}
# A_vendor_cue: P(o_vendor_cue | s_supply_state,s_thread_health); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_vendor_cue={((0.88,0.54),(0.64,0.18),(0.50,0.08)),((0.12,0.46),(0.36,0.82),(0.50,0.92))}
# B_supply_state: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_supply_state={((0.84,0.48,0.16),(0.12,0.42,0.48),(0.04,0.10,0.36)),((0.32,0.14,0.18),(0.62,0.62,0.50),(0.06,0.24,0.32)),((0.44,0.08,0.16),(0.46,0.60,0.42),(0.10,0.32,0.42)),((0.72,0.12,0.16),(0.22,0.34,0.48),(0.06,0.54,0.36))}
# B_thread_health: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_thread_health={((0.74,0.42),(0.26,0.58)),((0.42,0.20),(0.58,0.80)),((0.50,0.20),(0.50,0.80)),((0.50,0.26),(0.50,0.74))}
# C_transaction_readout: log-preferences over o_transaction_readout outcomes.
C_transaction_readout={(-1.70,0.50,2.20)}
# C_vendor_cue: log-preferences over o_vendor_cue outcomes.
C_vendor_cue={(-0.90,1.30)}
# D_supply_state: prior over s_supply_state levels; sums to 1.
D_supply_state={(0.74,0.20,0.06)}
# D_thread_health: prior over s_thread_health levels; sums to 1.
D_thread_health={(0.62,0.38)}
# E: habit prior over actions u0..u3; sums to 1.
E={(0.34,0.30,0.20,0.16)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_transaction_readout, o_vendor_cue | s_supply_state, s_thread_health) = A_transaction_readout[o | s] * A_vendor_cue[o | s]
# P(s_supply_state', s_thread_health' | s_supply_state, s_thread_health, u) = B_supply_state[u] * B_thread_health[u]
# Joint preference C(o) = C_transaction_readout[o_transaction_readout] + C_vendor_cue[o_vendor_cue]; joint prior D = D_supply_state x D_thread_health.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.34, 0.30, 0.20, 0.16) reflects habits of requiring onboarding and contacting existing channels, with lower habit for systematic quote clarification and final coordination. encoded numerically above.
# Mechanism: B_supply_state (size 3): onboarding u0 stalls unlisted 0.84, pushes quotes back to unlisted 0.48 and degrades coordinated 0.36; contact u1 turns unlisted into quote 0.62 and reopens follow-up; clarify u2 moves quote to quote 0.60 with some completion 0.32; coordinate u3 stalls unlisted 0.72, converts quote to purchase 0.54 and resets completed 0.36 with follow-up quote 0.48. B_thread_health (size 2): contact/clarify sustain responsive threads strongly (0.80 responsive), onboarding stalls them (responsive holds only 0.58), and coordinate leaves threads partially quiet (responsive 0.74).

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=14

## ActInfOntologyAnnotation
s_supply_state=HiddenStateFactor0
s_thread_health=HiddenStateFactor1
o_transaction_readout=ObservationModality0
o_vendor_cue=ObservationModality1
u=Action
A_transaction_readout=LikelihoodMatrixModality0
A_vendor_cue=LikelihoodMatrixModality1
B_supply_state=TransitionMatrixFactor0
B_thread_health=TransitionMatrixFactor1
C_transaction_readout=PreferenceModality0
C_vendor_cue=PreferenceModality1
D_supply_state=PriorFactor0
D_thread_health=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_supply_state: action_next_state_previous_state
b_tensor_order_thread_health: action_next_state_previous_state
num_hidden_states_supply_state: 3
num_hidden_states_thread_health: 2
num_obs_transaction_readout: 3
num_obs_vendor_cue: 2
num_timesteps: 14
gamma: 16.0

## Footer
Conversational Offline Marketplace v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M42 (Kenan Saleh: "AI will bring the rest of the offline world online").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
