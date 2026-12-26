## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
AI-Native Student Venture Launch

## ModelAnnotation
This illustrative factored categorical POMDP captures the student-entrepreneurship thesis in "The billion $ lemonade stand". A young AI-native founder chooses small_community_stand (u0), launch_niche_product (u1), or scale_globally (u2) over two state factors: s_attraction (passion_experiment, niche_launched, global_breakout) and s_reach_runway (local_fragile, local_durable, global_fragile, global_durable), folding audience reach and runway durability. Two observation modalities report o_traction_signal (lemonade_traction, niche_traction, breakout_traction) and o_community_signal (niche_core_weak, niche_core_strong), with C_traction_signal = (-2.0, 0.6, 2.6) and C_community_signal = (-0.5, 0.8). Launching converts passion to niche (0.60) and expands organically (0.44), scaling converts niche to breakout (0.72) but stalls from passion (0.60 stay) and fragments breakout (0.54 to niche), a community-rooted stand sustains breakout (0.66) but dilutes niches, and friendly enthusiasm or spillover mimics traction. Priors D_attraction = (0.62, 0.24, 0.14), D_reach_runway = (0.4176, 0.3024, 0.1624, 0.1176), and E = (0.42, 0.36, 0.22) start near a local passion experiment with a launch habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_attraction[3,1,type=float]
s_reach_runway[4,1,type=float]
o_traction_signal[3,1,type=int]
o_community_signal[2,1,type=int]
u[3,1,type=int]
A_traction_signal[3,3,4,type=float]
A_community_signal[2,3,4,type=float]
B_attraction[3,3,3,type=float]
B_reach_runway[3,4,4,type=float]
C_traction_signal[3,type=float]
C_community_signal[2,type=float]
D_attraction[3,type=float]
D_reach_runway[4,type=float]
E[3,type=float]

## Connections
D_attraction>s_attraction
D_reach_runway>s_reach_runway
(s_attraction,u)>B_attraction
(s_reach_runway,u)>B_reach_runway
(s_attraction,s_reach_runway)>A_traction_signal
A_traction_signal>o_traction_signal
C_traction_signal>o_traction_signal
(s_attraction,s_reach_runway)>A_community_signal
A_community_signal>o_community_signal
C_community_signal>o_community_signal
B_attraction>s_attraction
B_reach_runway>s_reach_runway

## InitialParameterization
# A_traction_signal[o_traction_signal | s_attraction, s_reach_runway]:
# outcomes (lemonade_traction, niche_traction, breakout_traction); every
# conditional over the 3x4 grid sums to 1. Passion experiments read lemonade
# 0.78-0.82 locally and 0.52-0.58 globally, where a viral moment can mimic
# breakout 0.18-0.20. Launched niches read niche 0.62-0.66 locally and 0.56-
# 0.58 globally with spillover breakout 0.32; breakouts read breakout 0.58-0.66
# locally and 0.76-0.82 globally while retaining niche core. Fragile runway
# slightly fattens noisy breakout/failure readouts. A_community_signal:
# outcomes (niche_core_weak, niche_core_strong); strong core rises from
# passion (0.14-0.26) through niche (0.52-0.64) to breakout (0.72-0.88).
A_traction_signal={
 ((0.82,0.78,0.58,0.52),(0.26,0.22,0.12,0.1),(0.1,0.08,0.04,0.02)),
 ((0.14,0.17,0.24,0.28),(0.62,0.66,0.56,0.58),(0.32,0.26,0.2,0.16)),
 ((0.04,0.05,0.18,0.2),(0.12,0.12,0.32,0.32),(0.58,0.66,0.76,0.82))
}
A_community_signal={
 ((0.86,0.86,0.74,0.74),(0.36,0.36,0.48,0.48),(0.28,0.28,0.12,0.12)),
 ((0.14,0.14,0.26,0.26),(0.64,0.64,0.52,0.52),(0.72,0.72,0.88,0.88))
}
# s_attraction controlled by u (columns are previous states, rows next states):
#   u0: from passion_experiment -> passion_experiment:0.68, niche_launched:0.24, global_breakout:0.08; from niche_launched -> passion_experiment:0.28, niche_launched:0.56, global_breakout:0.16; from global_breakout -> passion_experiment:0.12, niche_launched:0.22, global_breakout:0.66
#   u1: from passion_experiment -> passion_experiment:0.24, niche_launched:0.60, global_breakout:0.16; from niche_launched -> passion_experiment:0.10, niche_launched:0.46, global_breakout:0.44; from global_breakout -> passion_experiment:0.10, niche_launched:0.42, global_breakout:0.48
#   u2: from passion_experiment -> passion_experiment:0.60, niche_launched:0.28, global_breakout:0.12; from niche_launched -> passion_experiment:0.08, niche_launched:0.20, global_breakout:0.72; from global_breakout -> passion_experiment:0.16, niche_launched:0.54, global_breakout:0.30
# s_reach_runway controlled by u (columns are previous states, rows next states):
#   u0: from local_fragile -> local_fragile:0.63, local_durable:0.25, global_fragile:0.09, global_durable:0.03; from local_durable -> local_fragile:0.42, local_durable:0.46, global_fragile:0.06, global_durable:0.06; from global_fragile -> local_fragile:0.50, local_durable:0.20, global_fragile:0.22, global_durable:0.08; from global_durable -> local_fragile:0.34, local_durable:0.36, global_fragile:0.14, global_durable:0.16
#   u1: from local_fragile -> local_fragile:0.29, local_durable:0.33, global_fragile:0.17, global_durable:0.21; from local_durable -> local_fragile:0.17, local_durable:0.45, global_fragile:0.11, global_durable:0.27; from global_fragile -> local_fragile:0.21, local_durable:0.24, global_fragile:0.25, global_durable:0.30; from global_durable -> local_fragile:0.13, local_durable:0.32, global_fragile:0.15, global_durable:0.40
#   u2: from local_fragile -> local_fragile:0.27, local_durable:0.07, global_fragile:0.51, global_durable:0.15; from local_durable -> local_fragile:0.14, local_durable:0.20, global_fragile:0.28, global_durable:0.38; from global_fragile -> local_fragile:0.17, local_durable:0.05, global_fragile:0.61, global_durable:0.17; from global_durable -> local_fragile:0.09, local_durable:0.13, global_fragile:0.33, global_durable:0.45
B_attraction={
 ((0.68,0.28,0.12),(0.24,0.56,0.22),(0.08,0.16,0.66)),
 ((0.24,0.1,0.1),(0.6,0.46,0.42),(0.16,0.44,0.48)),
 ((0.6,0.08,0.16),(0.28,0.2,0.54),(0.12,0.72,0.3))
}
B_reach_runway={
 ((0.63,0.42,0.5,0.34),(0.25,0.46,0.2,0.36),(0.09,0.06,0.22,0.14),(0.03,0.06,0.08,0.16)),
 ((0.29,0.17,0.21,0.13),(0.33,0.45,0.24,0.32),(0.17,0.11,0.25,0.15),(0.21,0.27,0.3,0.4)),
 ((0.27,0.14,0.17,0.09),(0.07,0.2,0.05,0.13),(0.51,0.28,0.61,0.33),(0.15,0.38,0.17,0.45))
}
# C_traction_signal = (-2.0, 0.6, 2.6) for (lemonade, niche, breakout);
# C_community_signal = (-0.5, 0.8) for (weak, strong); joint preference sums.
C_traction_signal={(-2,0.6,2.6)}
C_community_signal={(-0.5,0.8)}
# D_attraction = (0.62, 0.24, 0.14); D_reach_runway = (0.4176, 0.3024,
# 0.1624, 0.1176) = audience (local .72 / global .28) x runway (fragile .58 / durable .42).
D_attraction={(0.62,0.24,0.14)}
D_reach_runway={(0.42,0.3,0.16,0.12)}
# E = (0.42, 0.36, 0.22) for (small stand, launch niche, scale globally).
E={(0.42,0.36,0.22)}

## Equations
# Factored categorical POMDP over state factors s_attraction (size 3: passion_experiment, niche_launched, global_breakout), s_reach_runway (size 4: local_fragile, local_durable, global_fragile, global_durable)
# and observation modalities o_traction_signal (size 3: lemonade_traction, niche_traction, breakout_traction), o_community_signal (size 2: niche_core_weak, niche_core_strong).
# P(o_traction_signal, o_community_signal | s_attraction, s_reach_runway) = product over modalities of A_<mod>[outcome | all factors].
# P(s_attraction_prime, s_reach_runway_prime | s_attraction, s_reach_runway, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_traction_signal[o_traction_signal] + C_community_signal[o_community_signal].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: niche launches convert a passion experiment into a launched niche
# and expand organically; scaling converts a launched niche into global breakout
# but stalls if premature and fragments an existing breakout while burning
# runway; a community-rooted stand preserves roots that sustain breakout at the
# cost of diluting earlier-stage ventures.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M29.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=18

## ActInfOntologyAnnotation
s_attraction=HiddenStateFactor0
s_reach_runway=HiddenStateFactor1
o_traction_signal=ObservationModality0
o_community_signal=ObservationModality1
u=Action
A_traction_signal=LikelihoodMatrixModality0
A_community_signal=LikelihoodMatrixModality1
B_attraction=TransitionMatrixFactor0
B_reach_runway=TransitionMatrixFactor1
C_traction_signal=PreferenceModality0
C_community_signal=PreferenceModality1
D_attraction=PriorFactor0
D_reach_runway=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_attraction: action_next_state_previous_state
b_tensor_order_reach_runway: action_next_state_previous_state
num_timesteps: 18
gamma: 16.0

## Footer
AI-Native Student Venture Launch v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M29 (Jonathan Lai: "The billion $ lemonade stand").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
