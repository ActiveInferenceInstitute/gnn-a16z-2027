## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Spiky-Specialist Team Assembly

## ModelAnnotation
This illustrative factored categorical POMDP encodes the specialist-hiring thesis in "Why specialists will win in AI-native startups". An AI-native startup founder chooses hire_consensus_generalist (u0), hire_spiky_specialist (u1), or equip_with_ai_leverage (u2) over two state factors: s_team (consensus_generalists, unmanaged_spiky_hire, ai_leveraged_specialists) and s_edge_coverage (consensus_thin, consensus_broad, spike_thin, spike_broad), which folds judgment edge (consensus vs non-consensus spike) and AI coverage of surrounding weaknesses (thin vs broad). Two observation modalities report o_output_signal (consensus_output, visible_specialist_edge, specialist_generalist_outperformance) and o_coverage_signal (weakness_exposed, weakness_covered), with C_output_signal = (-2.4, 0.5, 3.0) and C_coverage_signal = (-0.8, 0.7). Spiky hiring moves consensus to unmanaged (0.70) and creates a spike (0.76) but stacking spikes without AI support stalls (0.64 stays), AI leverage converts unmanaged to leveraged (0.62) and broadens coverage (0.74/0.88) but homogenizes a spike if over-applied, consensus hiring dilutes spikes (0.46 to consensus) yet complements a leveraged team (0.60 stays), and fluent consensus answers mimic visible edge. Priors D_team = (0.56, 0.26, 0.18), D_edge_coverage = (0.3472, 0.2128, 0.2728, 0.1672), and E = (0.48, 0.32, 0.20) start near consensus-thin with a consensus habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_team[3,1,type=float]
s_edge_coverage[4,1,type=float]
o_output_signal[3,1,type=int]
o_coverage_signal[2,1,type=int]
u[3,1,type=int]
A_output_signal[3,3,4,type=float]
A_coverage_signal[2,3,4,type=float]
B_team[3,3,3,type=float]
B_edge_coverage[3,4,4,type=float]
C_output_signal[3,type=float]
C_coverage_signal[2,type=float]
D_team[3,type=float]
D_edge_coverage[4,type=float]
E[3,type=float]

## Connections
D_team>s_team
D_edge_coverage>s_edge_coverage
(s_team,u)>B_team
(s_edge_coverage,u)>B_edge_coverage
(s_team,s_edge_coverage)>A_output_signal
A_output_signal>o_output_signal
C_output_signal>o_output_signal
(s_team,s_edge_coverage)>A_coverage_signal
A_coverage_signal>o_coverage_signal
C_coverage_signal>o_coverage_signal
B_team>s_team
B_edge_coverage>s_edge_coverage

## InitialParameterization
# A_output_signal[o_output_signal | s_team, s_edge_coverage]: outcomes
# (consensus_output, visible_specialist_edge, outperformance); conditional rows
# sum to 1 across the 3x4 grid. Consensus teams with consensus judgment read
# consensus 0.78-0.86, but a latent spike with broad coverage reads 0.44
# consensus / 0.32 edge / 0.24 outperformance. Unmanaged hires with spike read
# visible_edge 0.52 thin / 0.46 broad, with outweighing weaknesses exposing
# consensus-like output 0.40 thin / 0.26 broad. Leveraged teams with consensus
# judgment mostly read consensus (0.64-0.68); leveraged + spike + broad
# coverage reads outperformance 0.70. A_coverage_signal: outcomes (weakness
# exposed, covered); exposure falls with AI coverage (0.80/0.20 unmanaged thin
# to 0.08/0.92 leveraged broad).
A_output_signal={
 ((0.86,0.78,0.58,0.44),(0.66,0.52,0.4,0.26),(0.64,0.68,0.2,0.06)),
 ((0.1,0.14,0.3,0.32),(0.26,0.3,0.52,0.46),(0.24,0.22,0.48,0.24)),
 ((0.04,0.08,0.12,0.24),(0.08,0.18,0.08,0.28),(0.12,0.1,0.32,0.7))
}
A_coverage_signal={
 ((0.66,0.34,0.66,0.34),(0.8,0.26,0.8,0.26),(0.46,0.08,0.46,0.08)),
 ((0.34,0.66,0.34,0.66),(0.2,0.74,0.2,0.74),(0.54,0.92,0.54,0.92))
}
# s_team controlled by u (columns are previous states, rows next states):
#   u0: from consensus_generalists -> consensus_generalists:0.84, unmanaged_spiky_hire:0.10, ai_leveraged_specialists:0.06; from unmanaged_spiky_hire -> consensus_generalists:0.46, unmanaged_spiky_hire:0.40, ai_leveraged_specialists:0.14; from ai_leveraged_specialists -> consensus_generalists:0.14, unmanaged_spiky_hire:0.26, ai_leveraged_specialists:0.60
#   u1: from consensus_generalists -> consensus_generalists:0.18, unmanaged_spiky_hire:0.70, ai_leveraged_specialists:0.12; from unmanaged_spiky_hire -> consensus_generalists:0.24, unmanaged_spiky_hire:0.64, ai_leveraged_specialists:0.12; from ai_leveraged_specialists -> consensus_generalists:0.12, unmanaged_spiky_hire:0.38, ai_leveraged_specialists:0.50
#   u2: from consensus_generalists -> consensus_generalists:0.70, unmanaged_spiky_hire:0.14, ai_leveraged_specialists:0.16; from unmanaged_spiky_hire -> consensus_generalists:0.14, unmanaged_spiky_hire:0.26, ai_leveraged_specialists:0.60; from ai_leveraged_specialists -> consensus_generalists:0.24, unmanaged_spiky_hire:0.48, ai_leveraged_specialists:0.28
# s_edge_coverage controlled by u (columns are previous states, rows next states):
#   u0: from consensus_thin -> consensus_thin:0.62, consensus_broad:0.24, spike_thin:0.10, spike_broad:0.04; from consensus_broad -> consensus_thin:0.43, consensus_broad:0.43, spike_thin:0.07, spike_broad:0.07; from spike_thin -> consensus_thin:0.42, consensus_broad:0.16, spike_thin:0.30, spike_broad:0.12; from spike_broad -> consensus_thin:0.29, consensus_broad:0.29, spike_thin:0.21, spike_broad:0.21
#   u1: from consensus_thin -> consensus_thin:0.20, consensus_broad:0.04, spike_thin:0.62, spike_broad:0.14; from consensus_broad -> consensus_thin:0.14, consensus_broad:0.10, spike_thin:0.44, spike_broad:0.32; from spike_thin -> consensus_thin:0.10, consensus_broad:0.02, spike_thin:0.72, spike_broad:0.16; from spike_broad -> consensus_thin:0.07, consensus_broad:0.05, spike_thin:0.51, spike_broad:0.37
#   u2: from consensus_thin -> consensus_thin:0.16, consensus_broad:0.46, spike_thin:0.10, spike_broad:0.28; from consensus_broad -> consensus_thin:0.07, consensus_broad:0.55, spike_thin:0.05, spike_broad:0.33; from spike_thin -> consensus_thin:0.11, consensus_broad:0.31, spike_thin:0.15, spike_broad:0.43; from spike_broad -> consensus_thin:0.05, consensus_broad:0.37, spike_thin:0.07, spike_broad:0.51
B_team={
 ((0.84,0.46,0.14),(0.1,0.4,0.26),(0.06,0.14,0.6)),
 ((0.18,0.24,0.12),(0.7,0.64,0.38),(0.12,0.12,0.5)),
 ((0.7,0.14,0.24),(0.14,0.26,0.48),(0.16,0.6,0.28))
}
B_edge_coverage={
 ((0.62,0.43,0.42,0.29),(0.24,0.43,0.16,0.29),(0.1,0.07,0.3,0.21),(0.04,0.07,0.12,0.21)),
 ((0.2,0.14,0.1,0.07),(0.04,0.1,0.02,0.05),(0.62,0.44,0.72,0.51),(0.14,0.32,0.16,0.37)),
 ((0.16,0.07,0.11,0.05),(0.46,0.55,0.31,0.37),(0.1,0.05,0.15,0.07),(0.28,0.33,0.43,0.51))
}
# C_output_signal = (-2.8, 0.5, 3.2) for (consensus, visible_edge, outperformance); C_coverage_signal = (-0.8, 0.4) for (exposed, covered).
C_output_signal={(-2.8,0.5,3.2)}
C_coverage_signal={(-0.8,0.4)}
# D_team = (0.56, 0.26, 0.18); D_edge_coverage = (0.3472, 0.2128, 0.2728, 0.1672)
# = edge (consensus .56 / spike .44) x coverage (thin .62 / broad .38).
D_team={(0.6,0.24,0.16)}
D_edge_coverage={(0.4,0.2,0.26,0.14)}
# E = (0.48, 0.32, 0.20) for (consensus hire, spiky hire, AI leverage).
E={(0.48,0.32,0.2)}

## Equations
# Factored categorical POMDP over state factors s_team (size 3: consensus_generalists, unmanaged_spiky_hire, ai_leveraged_specialists), s_edge_coverage (size 4: consensus_thin, consensus_broad, spike_thin, spike_broad)
# and observation modalities o_output_signal (size 3: consensus_output, visible_specialist_edge, specialist_generalist_outperformance), o_coverage_signal (size 2: weakness_exposed, weakness_covered).
# P(o_output_signal, o_coverage_signal | s_team, s_edge_coverage) = product over modalities of A_<mod>[outcome | all factors].
# P(s_team_prime, s_edge_coverage_prime | s_team, s_edge_coverage, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_output_signal[o_output_signal] + C_coverage_signal[o_coverage_signal].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: spiky hiring creates an unmanaged spike from a consensus team but
# stacking spikes without AI support multiplies weaknesses; AI leverage covers
# surrounding weaknesses and converts unmanaged spikes into a leveraged team
# yet saturates or homogenizes if over-applied; consensus hiring dilutes spikes
# while complementing an already leveraged team with routine breadth.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M30.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=16

## ActInfOntologyAnnotation
s_team=HiddenStateFactor0
s_edge_coverage=HiddenStateFactor1
o_output_signal=ObservationModality0
o_coverage_signal=ObservationModality1
u=Action
A_output_signal=LikelihoodMatrixModality0
A_coverage_signal=LikelihoodMatrixModality1
B_team=TransitionMatrixFactor0
B_edge_coverage=TransitionMatrixFactor1
C_output_signal=PreferenceModality0
C_coverage_signal=PreferenceModality1
D_team=PriorFactor0
D_edge_coverage=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_team: action_next_state_previous_state
b_tensor_order_edge_coverage: action_next_state_previous_state
num_timesteps: 16
gamma: 16.0

## Footer
Spiky-Specialist Team Assembly v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M30 (Tom Hammer: "Why specialists will win in AI-native startups").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
