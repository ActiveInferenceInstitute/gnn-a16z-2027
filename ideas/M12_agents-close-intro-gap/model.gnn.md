## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A factored categorical Active Inference model of Erik Torenberg's agent-mediated introduction thesis, in which a personal introduction agent advances potential connections under scarce attention. State factor s_consent has levels unsurfaced, identified, and mutual_yes while s_trust tracks fragile_attention versus earned_trust; consent and trust can vary independently because a promising overlap can appear before either side's agent has compared preferences. Modalities o_signal (no_or_decline, one_sided, mutual_yes_signal) and o_attention (cold_or_unread, warm_reply) provide noisy interest and attention readouts across all state combinations; one-sided signals dominate identified overlap (0.66) and mutual yes is rare before confirmation (0.08/0.20). Actions are u[0] Scan overlaps, u[1] Private agent comparison, and u[2] Make introduction. Log-preferences C_signal = (-2.4, 0.05, 2.5) and C_attention = (-0.5, 0.4) penalize decline/cold outreach and reward mutual yes and warm replies, while D_consent = (0.64, 0.24, 0.12), D_trust = (0.72, 0.28), and E = (0.42, 0.24, 0.34) start mostly unsurfaced and attention-fragile with habit toward scanning/direct intros; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_consent[3,1,type=float]
s_trust[2,1,type=float]
o_signal[3,1,type=int]
o_attention[2,1,type=int]
u[3,1,type=int]
A_signal[3,3,2,type=float]
A_attention[2,3,2,type=float]
B_consent[3,3,3,type=float]
B_trust[3,2,2,type=float]
C_signal[3,type=float]
C_attention[2,type=float]
D_consent[3,type=float]
D_trust[2,type=float]
E[3,type=float]

## Connections

D_consent>s_consent
(s_consent,u)>B_consent
B_consent>s_consent
D_trust>s_trust
(s_trust,u)>B_trust
B_trust>s_trust
(s_consent,s_trust)>A_signal
A_signal>o_signal
C_signal>o_signal
(s_consent,s_trust)>A_attention
A_attention>o_attention
C_attention>o_attention

## InitialParameterization

# A_signal[outcome, s_consent, s_trust]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: No/decline dominates unsurfaced states (0.62-0.72), one-sided peaks at identified consent (0.66), and mutual_yes_signal is rare before confirmation (0.08 fragile, 0.20 earned) but rises under mutual_yes with trust (0.60/0.80).
A_signal={
 ((0.720, 0.620), (0.260, 0.140), (0.120, 0.040)),
 ((0.240, 0.320), (0.660, 0.660), (0.280, 0.160)),
 ((0.040, 0.060), (0.080, 0.200), (0.600, 0.800))
}

# A_attention[outcome, s_consent, s_trust]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Warm replies increase with identified consent and earned trust (0.66/0.88) but cold/unread persists even at mutual_yes with fragile attention (0.40), making attention a noisy, asymmetric trust signal.
A_attention={
 ((0.820, 0.680), (0.580, 0.340), (0.400, 0.120)),
 ((0.180, 0.320), (0.420, 0.660), (0.600, 0.880))
}

# B_consent[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: unsurfaced, identified, mutual_yes.
# Domain reading: Scanning discovers unsurfaced->identified (0.58) but dilutes mutual_yes (mutual->mutual 0.42); private comparison resolves identified->mutual_yes (0.62) while over-checking confirmed consent (0.58 mutual, 0.32 identified); premature introduction from unsurfaced stays unsurfaced 0.80 and from identified drops to unsurfaced 0.46, whereas confirmed mutual_yes lands (0.78).
B_consent={
 ((0.340, 0.260, 0.140),(0.580, 0.600, 0.440),(0.080, 0.140, 0.420)),
 ((0.560, 0.080, 0.100),(0.340, 0.300, 0.320),(0.100, 0.620, 0.580)),
 ((0.800, 0.460, 0.060),(0.160, 0.400, 0.160),(0.040, 0.140, 0.780))
}

# B_trust[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: fragile_attention, earned_trust.
# Domain reading: Scanning slowly builds trust (fragile->earned 0.26); private comparison builds trust best while staying quiet (0.48/0.84); introduction from fragile attention risks trust damage (earned 0.34) while confirmed intros on earned trust mostly reinforce it (0.78).
B_trust={
 ((0.740, 0.260),(0.260, 0.740)),
 ((0.520, 0.160),(0.480, 0.840)),
 ((0.660, 0.220),(0.340, 0.780))
}

# C_signal[outcome] log-preferences over no_or_decline, one_sided, mutual_yes_signal.
C_signal={(-2.400, 0.050, 2.500)}

# C_attention[outcome] log-preferences over cold_or_unread, warm_reply.
C_attention={(-0.500, 0.400)}

# D_consent[state] prior over unsurfaced, identified, mutual_yes.
D_consent={(0.640, 0.240, 0.120)}

# D_trust[state] prior over fragile_attention, earned_trust.
D_trust={(0.720, 0.280)}

# E[action] habit prior over Scan overlaps, Private agent comparison, Make introduction.
E={(0.420, 0.240, 0.340)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_consent, s_trust) and joint observation o = (o_signal, o_attention).
# Generative factorization: P(o | s) = A_signal[o_signal | s_consent,s_trust] * A_attention[o_attention | s_consent,s_trust].
# Action-conditioned transitions: P(s' | s, u) = B_consent[s_consent' | s_consent, u] * B_trust[s_trust' | s_trust, u].
# Observation log-preference (additive across modalities): C(o) = C_signal[o_signal] + C_attention[o_attention], with C_signal = {(-2.400, 0.050, 2.500)}; C_attention = {(-0.500, 0.400)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.420, 0.240, 0.340)} and gamma = 16.
# Mechanism: u[0] scanning surfaces candidate overlaps; u[1] private agent comparison confirms mutual consent while building earned trust; u[2] introduction risks decline and trust damage when consent or trust is fragile but converts confirmed mutual consent into a durable connection.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M12.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_consent=HiddenStateFactor0
s_trust=HiddenStateFactor1
o_signal=ObservationModality0
o_attention=ObservationModality1
u=Action
A_signal=LikelihoodMatrixModality0
A_attention=LikelihoodMatrixModality1
B_consent=TransitionMatrixFactor0
B_trust=TransitionMatrixFactor1
C_signal=PreferenceModality0
C_attention=PreferenceModality1
D_consent=PriorFactor0
D_trust=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_consent: action_next_state_previous_state
b_tensor_order_trust: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Mutual-Consent Introduction Agent v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M12; illustrative model, not an empirical forecast.

## Signature

pending
