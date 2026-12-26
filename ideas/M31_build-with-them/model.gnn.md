## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Design-Partner Discovery Loop

## ModelAnnotation
This illustrative factored categorical POMDP models the design-partner-first playbook in "Build with them, not for them". A pre-seed or seed founder chooses build_from_whiteboard/product vision (u0), co_build_with_design_partner (u1), or test_paid_pull (u2) over two state factors: s_evidence (speculative_build, partner_shaped_learning, validated_pull) and s_alignment_capture (friendly_captured, friendly_kept, committed_captured, committed_kept), which folds partner commitment and roadmap control. Two observation modalities report o_market_signal (thin_or_no_signal, partner_engagement, paid_pull_expansion) and o_roadmap_signal (roadmap_captured, vision_kept), with C_market_signal = (-2.6, 0.6, 2.4) and C_roadmap_signal = (-0.8, 0.6). Co-building converts speculative build to partner-shaped learning (0.78) and friendly to committed partners (0.66) but one-off custom work traps the loop (0.60 stay) and erodes validated pull (0.60 back); paid-pull testing converts partner learning (0.70) but stalls from guesses (0.66) and procurement (0.24 stays), while vision-led whiteboard building fails before partners yet sustains validated pull against roadmap capture (0.76 stay). Priors D_evidence = (0.62, 0.24, 0.14), D_alignment_capture = (0.2856, 0.3944, 0.1344, 0.1856), and E = (0.46, 0.34, 0.20) start near speculative-friendly with a build-first habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_evidence[3,1,type=float]
s_alignment_capture[4,1,type=float]
o_market_signal[3,1,type=int]
o_roadmap_signal[2,1,type=int]
u[3,1,type=int]
A_market_signal[3,3,4,type=float]
A_roadmap_signal[2,3,4,type=float]
B_evidence[3,3,3,type=float]
B_alignment_capture[3,4,4,type=float]
C_market_signal[3,type=float]
C_roadmap_signal[2,type=float]
D_evidence[3,type=float]
D_alignment_capture[4,type=float]
E[3,type=float]

## Connections
D_evidence>s_evidence
D_alignment_capture>s_alignment_capture
(s_evidence,u)>B_evidence
(s_alignment_capture,u)>B_alignment_capture
(s_evidence,s_alignment_capture)>A_market_signal
A_market_signal>o_market_signal
C_market_signal>o_market_signal
(s_evidence,s_alignment_capture)>A_roadmap_signal
A_roadmap_signal>o_roadmap_signal
C_roadmap_signal>o_roadmap_signal
B_evidence>s_evidence
B_alignment_capture>s_alignment_capture

## InitialParameterization
# A_market_signal[o_market_signal | s_evidence, s_alignment_capture]: outcomes
# (thin_or_no_signal, partner_engagement, paid_pull_expansion); rows sum to 1
# over the 3x4 grid. Speculative friendly states read engagement 0.34-0.42 and thin 0.50-0.58;
# speculative committed states read paid 0.18-0.22;
# partner-shaped committed states read engagement 0.64-0.66 and paid 0.24-
# 0.28; validated pull with vision kept reads paid 0.66-0.80 whereas captured
# roadmaps muddy paid pull to 0.30-0.54. A_roadmap_signal: outcomes (captured,
# vision_kept); kept alignment reads vision_kept 0.82-0.94 across evidence,
# while captured alignment still looks vision_kept 0.22-0.42 -- false
# confidence from polite partner engagement.
A_market_signal={
 ((0.5,0.58,0.28,0.34),(0.26,0.18,0.1,0.08),(0.22,0.04,0.12,0.02)),
 ((0.42,0.34,0.5,0.48),(0.58,0.64,0.66,0.64),(0.48,0.3,0.34,0.18)),
 ((0.08,0.08,0.22,0.18),(0.16,0.18,0.24,0.28),(0.3,0.66,0.54,0.8))
}
A_roadmap_signal={
 ((0.78,0.18,0.78,0.18),(0.66,0.14,0.66,0.14),(0.58,0.06,0.58,0.06)),
 ((0.22,0.82,0.22,0.82),(0.34,0.86,0.34,0.86),(0.42,0.94,0.42,0.94))
}
# s_evidence controlled by u (columns are previous states, rows next states):
#   u0: from speculative_build -> speculative_build:0.84, partner_shaped_learning:0.12, validated_pull:0.04; from partner_shaped_learning -> speculative_build:0.58, partner_shaped_learning:0.32, validated_pull:0.10; from validated_pull -> speculative_build:0.04, partner_shaped_learning:0.20, validated_pull:0.76
#   u1: from speculative_build -> speculative_build:0.10, partner_shaped_learning:0.78, validated_pull:0.12; from partner_shaped_learning -> speculative_build:0.04, partner_shaped_learning:0.60, validated_pull:0.36; from validated_pull -> speculative_build:0.06, partner_shaped_learning:0.60, validated_pull:0.34
#   u2: from speculative_build -> speculative_build:0.66, partner_shaped_learning:0.24, validated_pull:0.10; from partner_shaped_learning -> speculative_build:0.06, partner_shaped_learning:0.24, validated_pull:0.70; from validated_pull -> speculative_build:0.10, partner_shaped_learning:0.62, validated_pull:0.28
# s_alignment_capture controlled by u (columns are previous states, rows next states):
#   u0: from friendly_captured -> friendly_captured:0.21, friendly_kept:0.61, committed_captured:0.05, committed_kept:0.13; from friendly_kept -> friendly_captured:0.05, friendly_kept:0.77, committed_captured:0.01, committed_kept:0.17; from committed_captured -> friendly_captured:0.12, friendly_kept:0.36, committed_captured:0.14, committed_kept:0.38; from committed_kept -> friendly_captured:0.03, friendly_kept:0.45, committed_captured:0.03, committed_kept:0.49
#   u1: from friendly_captured -> friendly_captured:0.20, friendly_kept:0.14, committed_captured:0.38, committed_kept:0.28; from friendly_kept -> friendly_captured:0.08, friendly_kept:0.26, committed_captured:0.16, committed_kept:0.50; from committed_captured -> friendly_captured:0.06, friendly_kept:0.04, committed_captured:0.52, committed_kept:0.38; from committed_kept -> friendly_captured:0.02, friendly_kept:0.08, committed_captured:0.22, committed_kept:0.68
#   u2: from friendly_captured -> friendly_captured:0.22, friendly_kept:0.30, committed_captured:0.20, committed_kept:0.28; from friendly_kept -> friendly_captured:0.08, friendly_kept:0.44, committed_captured:0.08, committed_kept:0.40; from committed_captured -> friendly_captured:0.07, friendly_kept:0.09, committed_captured:0.35, committed_kept:0.49; from committed_kept -> friendly_captured:0.03, friendly_kept:0.13, committed_captured:0.13, committed_kept:0.71
B_evidence={
 ((0.84,0.58,0.04),(0.12,0.32,0.2),(0.04,0.1,0.76)),
 ((0.1,0.04,0.06),(0.78,0.6,0.6),(0.12,0.36,0.34)),
 ((0.66,0.06,0.1),(0.24,0.24,0.62),(0.1,0.7,0.28))
}
B_alignment_capture={
 ((0.21,0.05,0.12,0.03),(0.61,0.77,0.36,0.45),(0.05,0.01,0.14,0.03),(0.13,0.17,0.38,0.49)),
 ((0.2,0.08,0.06,0.02),(0.14,0.26,0.04,0.08),(0.38,0.16,0.52,0.22),(0.28,0.5,0.38,0.68)),
 ((0.22,0.08,0.07,0.03),(0.3,0.44,0.09,0.13),(0.2,0.08,0.35,0.13),(0.28,0.4,0.49,0.71))
}
# C_market_signal = (-2.6, 0.6, 2.4) for (thin/no, engagement, paid pull);
# C_roadmap_signal = (-0.8, 0.6) for (captured, vision kept); joint preference
# sums modalities.
C_market_signal={(-2.6,0.6,2.4)}
C_roadmap_signal={(-0.8,0.6)}
# D_evidence = (0.62, 0.24, 0.14); D_alignment_capture = (0.2856, 0.3944,
# 0.1344, 0.1856) = partner commitment (friendly .68 / committed .32) x
# roadmap control (captured .42 / founder-kept .58).
D_evidence={(0.62,0.24,0.14)}
D_alignment_capture={(0.29,0.39,0.13,0.19)}
# E = (0.46, 0.34, 0.20) for (whiteboard/vision build, co-build, paid-pull test).
E={(0.46,0.34,0.2)}

## Equations
# Factored categorical POMDP over state factors s_evidence (size 3: speculative_build, partner_shaped_learning, validated_pull), s_alignment_capture (size 4: friendly_captured, friendly_kept, committed_captured, committed_kept)
# and observation modalities o_market_signal (size 3: thin_or_no_signal, partner_engagement, paid_pull_expansion), o_roadmap_signal (size 2: roadmap_captured, vision_kept).
# P(o_market_signal, o_roadmap_signal | s_evidence, s_alignment_capture) = product over modalities of A_<mod>[outcome | all factors].
# P(s_evidence_prime, s_alignment_capture_prime | s_evidence, s_alignment_capture, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_market_signal[o_market_signal] + C_roadmap_signal[o_roadmap_signal].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: co-building moves speculative build to partner-shaped learning and
# converts friendly prospects into committed partners, but one-off custom work
# can trap the loop and loud partners can capture the roadmap; paid-pull testing
# converts partner learning into validated pull, stalls from guesses, and
# erodes pull under repeated selling pressure; vision-led building fails as an
# old build-first playbook yet preserves validated pull against roadmap capture.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M31.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_evidence=HiddenStateFactor0
s_alignment_capture=HiddenStateFactor1
o_market_signal=ObservationModality0
o_roadmap_signal=ObservationModality1
u=Action
A_market_signal=LikelihoodMatrixModality0
A_roadmap_signal=LikelihoodMatrixModality1
B_evidence=TransitionMatrixFactor0
B_alignment_capture=TransitionMatrixFactor1
C_market_signal=PreferenceModality0
C_roadmap_signal=PreferenceModality1
D_evidence=PriorFactor0
D_alignment_capture=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_evidence: action_next_state_previous_state
b_tensor_order_alignment_capture: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Design-Partner Discovery Loop v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M31 (Marcus Segal: "Build with them, not for them").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
