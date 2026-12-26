## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Pre-Intent Proactive Commerce

## ModelAnnotation
A proactive shopping agent acting for a person decides among waiting for an explicit request, suggesting from device signals, or buying proactively. The model is an illustrative factored categorical POMDP with exactly two state factors: s_context_quality (Context quality, size 3: sparse_telemetry/conflicting_signals/converged_evidence) and s_trust_consent (Trust and consent, size 2: fragile_consent/granted_consent), giving 6 joint states. Two observation modalities separate o_multimodal_need (Multimodal need readout, size 3: no_clear_signal/plausible_candidate/matched_fit) and o_consent_backlash (Consent backlash readout, size 2: no_backlash/privacy_backlash). One control factor chooses among 3 actions (u0 Wait for explicit request, u1 Suggest from device signals, u2 Buy proactively); preference is C_multimodal_need=(-1.6, 0.4, 1.9) ranks matched_fit above plausible_candidate above no_clear_signal, and C_consent_backlash=(0.35, -1.25) strongly prefers no_backlash over privacy_backlash; joint C sums both modality preferences. Prior is D_context_quality=(0.58, 0.28, 0.14) starts mostly sparse because agents are only as good as their context; D_trust_consent=(0.55, 0.45) starts slightly fragile but open to consent, making joint prior product favor sparse/fragile states. Habit is E=(0.46, 0.32, 0.22) over wait/suggest/buy carries the chat-window habit of waiting for explicit requests, with suggestion second and proactive buying least habitual. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.

## StateSpaceBlock
s_context_quality[3,1,type=float]
s_trust_consent[2,1,type=float]
o_multimodal_need[3,1,type=int]
o_consent_backlash[2,1,type=int]
u[3,1,type=int]
A_multimodal_need[3,3,2,type=float]
A_consent_backlash[2,3,2,type=float]
B_context_quality[3,3,3,type=float]
B_trust_consent[3,2,2,type=float]
C_multimodal_need[3,type=float]
C_consent_backlash[2,type=float]
D_context_quality[3,type=float]
D_trust_consent[2,type=float]
E[3,type=float]

## Connections
D_context_quality>s_context_quality
B_context_quality>s_context_quality
(s_context_quality,u)>B_context_quality
D_trust_consent>s_trust_consent
B_trust_consent>s_trust_consent
(s_trust_consent,u)>B_trust_consent
(s_context_quality,s_trust_consent)>A_multimodal_need
A_multimodal_need>o_multimodal_need
C_multimodal_need>o_multimodal_need
(s_context_quality,s_trust_consent)>A_consent_backlash
A_consent_backlash>o_consent_backlash
C_consent_backlash>o_consent_backlash

## InitialParameterization
# s_context_quality: levels ['sparse_telemetry', 'conflicting_signals', 'converged_evidence'] — Quality of device-derived context: sparse or stale telemetry, rich but conflicting multi-modal signals from wearables/fridge/cameras/mirrors/wardrobe, or converging evidence that confirms a need.
# s_trust_consent: levels ['fragile_consent', 'granted_consent'] — Whether the person trusts the agent with data-capturing devices; privacy backlash or nagging suggestions can lock trust in a fragile state, while good feedback can grant or sustain consent.
# o_multimodal_need: levels ['no_clear_signal', 'plausible_candidate', 'matched_fit'] — Outcome/readout of the agent's inferred need: unclear or mismatched signal, a plausible product candidate, or a well-matched fit to body/home/habits.
# o_consent_backlash: levels ['no_backlash', 'privacy_backlash'] — Observed user reaction to data use or a proactive move: no backlash, or a privacy/trust backlash signal from overreach or nagging.
# A_multimodal_need: P(o_multimodal_need | s_context_quality,s_trust_consent); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_multimodal_need={((0.86,0.74),(0.30,0.20),(0.10,0.03)),((0.12,0.22),(0.62,0.66),(0.36,0.11)),((0.02,0.04),(0.08,0.14),(0.54,0.86))}
# A_consent_backlash: P(o_consent_backlash | s_context_quality,s_trust_consent); outcomes axis first, each outcome distribution sums to 1 for every factor combination.
A_consent_backlash={((0.55,0.78),(0.62,0.88),(0.80,0.96)),((0.45,0.22),(0.38,0.12),(0.20,0.04))}
# B_context_quality: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_context_quality={((0.38,0.44,0.18),(0.54,0.42,0.40),(0.08,0.14,0.42)),((0.58,0.18,0.26),(0.35,0.38,0.48),(0.07,0.44,0.26)),((0.76,0.31,0.12),(0.18,0.37,0.36),(0.06,0.32,0.52))}
# B_trust_consent: action slices outer (action_next_state_previous_state), rows next state, columns previous state; every column sums to 1 per action.
B_trust_consent={((0.72,0.14),(0.28,0.86)),((0.58,0.24),(0.42,0.76)),((0.84,0.34),(0.16,0.66))}
# C_multimodal_need: log-preferences over o_multimodal_need outcomes.
C_multimodal_need={(-1.60,0.40,1.90)}
# C_consent_backlash: log-preferences over o_consent_backlash outcomes.
C_consent_backlash={(0.35,-1.25)}
# D_context_quality: prior over s_context_quality levels; sums to 1.
D_context_quality={(0.58,0.28,0.14)}
# D_trust_consent: prior over s_trust_consent levels; sums to 1.
D_trust_consent={(0.55,0.45)}
# E: habit prior over actions u0..u2; sums to 1.
E={(0.46,0.32,0.22)}

## Equations
# Factored categorical POMDP over two state factors and two observation modalities:
# P(o_multimodal_need, o_consent_backlash | s_context_quality, s_trust_consent) = A_multimodal_need[o | s] * A_consent_backlash[o | s]
# P(s_context_quality', s_trust_consent' | s_context_quality, s_trust_consent, u) = B_context_quality[u] * B_trust_consent[u]
# Joint preference C(o) = C_multimodal_need[o_multimodal_need] + C_consent_backlash[o_consent_backlash]; joint prior D = D_context_quality x D_trust_consent.
# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').
# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).
# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.46, 0.32, 0.22) over wait/suggest/buy carries the chat-window habit of waiting for explicit requests, with suggestion second and proactive buying least habitual. encoded numerically above.
# Mechanism: Two action-conditioned factors: B_context_quality (size 3) with u0 wait turning sparse to conflicting 0.54 but letting conflicting drift to sparse 0.44 and converged drift to conflicting 0.40/hold 0.42; u1 suggest converting conflicting to converged 0.44 while converging context fatigues (s2 0.26); u2 buy keeping sparse under-informed 0.76 and causing trust retreat from conflicting (sparse 0.31/converged 0.32). B_trust_consent (size 2) has wait preserve trust (fragile 0.72/granted 0.86), suggestion build consent from fragile (granted 0.42) but mildly fatigue granted (0.76), and proactive buying lock fragile consent (fragile 0.84) while partly risking granted consent (fragile 0.34).

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_context_quality=HiddenStateFactor0
s_trust_consent=HiddenStateFactor1
o_multimodal_need=ObservationModality0
o_consent_backlash=ObservationModality1
u=Action
A_multimodal_need=LikelihoodMatrixModality0
A_consent_backlash=LikelihoodMatrixModality1
B_context_quality=TransitionMatrixFactor0
B_trust_consent=TransitionMatrixFactor1
C_multimodal_need=PreferenceModality0
C_consent_backlash=PreferenceModality1
D_context_quality=PriorFactor0
D_trust_consent=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_context_quality: action_next_state_previous_state
b_tensor_order_trust_consent: action_next_state_previous_state
num_hidden_states_context_quality: 3
num_hidden_states_trust_consent: 2
num_obs_multimodal_need: 3
num_obs_consent_backlash: 2
num_timesteps: 12
gamma: 16.0

## Footer
Pre-Intent Proactive Commerce v6.0.0 - GNN representation of a16z Big Ideas 2027 idea M39 (Noah Levine: "Agents and devices unlock ‘proactive commerce’: buy before you ask").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
