## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

A factored categorical Active Inference model of Julie Yoo's Phase ∞ science-plus-services convergence thesis, in which a healthcare product or services leader decides whether to keep siloed handoffs, mine real-world data, build the Phase ∞ bridge, or establish consent and endpoints. State factor s_loop_stage distinguishes siloed_handoff, signal_captured, and perpetual_evidence_loop while the second factor s_readiness encodes four combined consent-and-endpoint postures (both_gaps, endpoints_only, consent_only, both_ready), because validated real-world evidence requires both consent/privacy readiness and validated measures/endpoints. Modalities o_evidence (blind_handoff, real_world_signal, validated_evidence) and o_dataflow (fragmented_data, continuous_stream) report noisy evidence and connectivity across all 3x4 state combinations. Actions are u[0] Keep siloed handoff, u[1] Mine real-world data, u[2] Build Phase-Infinity bridge, and u[3] Establish consent and endpoints. Log-preferences C_evidence = (-1.7, 0.35, 1.75) and C_dataflow = (-0.45, 0.4) reward validated evidence and continuous consented streams over blind handoffs; D_loop_stage = (0.62, 0.24, 0.14), D_readiness = (0.476, 0.224, 0.204, 0.096), and E = (0.44, 0.24, 0.18, 0.14) start mostly siloed with both consent and endpoint gaps and a siloed-handoff habit; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_loop_stage[3,1,type=float]
s_readiness[4,1,type=float]
o_evidence[3,1,type=int]
o_dataflow[2,1,type=int]
u[4,1,type=int]
A_evidence[3,3,4,type=float]
A_dataflow[2,3,4,type=float]
B_loop_stage[4,3,3,type=float]
B_readiness[4,4,4,type=float]
C_evidence[3,type=float]
C_dataflow[2,type=float]
D_loop_stage[3,type=float]
D_readiness[4,type=float]
E[4,type=float]

## Connections

D_loop_stage>s_loop_stage
(s_loop_stage,u)>B_loop_stage
B_loop_stage>s_loop_stage
D_readiness>s_readiness
(s_readiness,u)>B_readiness
B_readiness>s_readiness
(s_loop_stage,s_readiness)>A_evidence
A_evidence>o_evidence
C_evidence>o_evidence
(s_loop_stage,s_readiness)>A_dataflow
A_dataflow>o_dataflow
C_dataflow>o_dataflow

## InitialParameterization

# A_evidence[outcome, s_loop_stage, s_readiness]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Blind_handoff dominates siloed states (0.58-0.78), real_world_signal dominates signal_captured (0.54-0.62), and validated_evidence reaches 0.76 only at perpetual_evidence_loop with both_ready readiness; with only consent or only endpoints even a loop shows blind 0.18-0.30 and signal 0.38-0.44, and signal_captured with both_gaps yields validated evidence only 0.10.
A_evidence={
 ((0.780, 0.720, 0.640, 0.580), (0.340, 0.280, 0.260, 0.160), (0.300, 0.220, 0.180, 0.060)),
 ((0.180, 0.220, 0.280, 0.320), (0.560, 0.540, 0.620, 0.580), (0.440, 0.380, 0.420, 0.180)),
 ((0.040, 0.060, 0.080, 0.100), (0.100, 0.180, 0.120, 0.260), (0.260, 0.400, 0.400, 0.760))
}

# A_dataflow[outcome, s_loop_stage, s_readiness]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Continuous_stream rises from 0.14 in siloed/both_gaps to 0.90 in perpetual_evidence_loop/both_ready; readiness levels with consent_only flow more continuously than endpoints_only, while fragmented data persists even in signal_captured states (0.42-0.72), making connectivity a noisy loop-and-consent signal.
A_dataflow={
 ((0.860, 0.780, 0.600, 0.520), (0.720, 0.620, 0.420, 0.280), (0.640, 0.520, 0.260, 0.100)),
 ((0.140, 0.220, 0.400, 0.480), (0.280, 0.380, 0.580, 0.720), (0.360, 0.480, 0.740, 0.900))
}

# B_loop_stage[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: siloed_handoff, signal_captured, perpetual_evidence_loop.
# Domain reading: Siloed handoff u[0] relies on existing direct channels from siloed (signal 0.38) but decays signal->siloed 0.48 and loop->signal 0.52; mining u[1] is slow from siloed (0.58 stays) but converts signal->loop 0.52 and keeps loop fed (0.46 loop); bridge u[2] stalls from siloed (0.70 stays), converts signal->loop 0.70, and decays loop->signal 0.42; consent/endpoint investment u[3] does not create a loop directly (siloed stays 0.64) but supports signal->loop 0.34 and loop->loop 0.56.
B_loop_stage={
 ((0.540, 0.480, 0.340),(0.380, 0.360, 0.520),(0.080, 0.160, 0.140)),
 ((0.580, 0.120, 0.080),(0.360, 0.360, 0.460),(0.060, 0.520, 0.460)),
 ((0.700, 0.100, 0.160),(0.220, 0.200, 0.420),(0.080, 0.700, 0.420)),
 ((0.640, 0.120, 0.100),(0.280, 0.540, 0.340),(0.080, 0.340, 0.560))
}

# B_readiness[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: both_gaps, endpoints_only, consent_only, both_ready.
# Domain reading: The four-level s_readiness factor has action-conditioned transition probabilities composed from independent consent and endpoint mechanisms. Establish consent and endpoints u[3] moves both_gaps toward both_ready most strongly (consent ready 0.75 and endpoints validated 0.80 in component terms); mining u[1] and bridge u[2] partially improve readiness; siloed handoff u[0] lets both consent and endpoint validation lapse (ready->gap probabilities 0.34 and 0.32 in components).
B_readiness={
 ((0.672, 0.262, 0.279, 0.109),(0.148, 0.558, 0.061, 0.231),(0.148, 0.058, 0.541, 0.211),(0.032, 0.122, 0.119, 0.449)),
 ((0.302, 0.130, 0.112, 0.048),(0.238, 0.410, 0.088, 0.152),(0.258, 0.110, 0.448, 0.192),(0.202, 0.350, 0.352, 0.608)),
 ((0.298, 0.112, 0.077, 0.029),(0.322, 0.508, 0.083, 0.131),(0.182, 0.068, 0.403, 0.151),(0.198, 0.312, 0.437, 0.689)),
 ((0.050, 0.015, 0.016, 0.005),(0.200, 0.235, 0.064, 0.075),(0.150, 0.045, 0.184, 0.055),(0.600, 0.705, 0.736, 0.865))
}

# C_evidence[outcome] log-preferences over blind_handoff, real_world_signal, validated_evidence.
C_evidence={(-1.700, 0.350, 1.750)}

# C_dataflow[outcome] log-preferences over fragmented_data, continuous_stream.
C_dataflow={(-0.450, 0.400)}

# D_loop_stage[state] prior over siloed_handoff, signal_captured, perpetual_evidence_loop.
D_loop_stage={(0.620, 0.240, 0.140)}

# D_readiness[state] prior over both_gaps, endpoints_only, consent_only, both_ready.
D_readiness={(0.476, 0.224, 0.204, 0.096)}

# E[action] habit prior over Keep siloed handoff, Mine real-world data, Build Phase-Infinity bridge, Establish consent and endpoints.
E={(0.440, 0.240, 0.180, 0.140)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_loop_stage, s_readiness) and joint observation o = (o_evidence, o_dataflow).
# Generative factorization: P(o | s) = A_evidence[o_evidence | s_loop_stage,s_readiness] * A_dataflow[o_dataflow | s_loop_stage,s_readiness].
# Action-conditioned transitions: P(s' | s, u) = B_loop_stage[s_loop_stage' | s_loop_stage, u] * B_readiness[s_readiness' | s_readiness, u].
# Observation log-preference (additive across modalities): C(o) = C_evidence[o_evidence] + C_dataflow[o_dataflow], with C_evidence = {(-1.700, 0.350, 1.750)}; C_dataflow = {(-0.450, 0.400)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.440, 0.240, 0.180, 0.140)} and gamma = 16.
# Mechanism: u[3] establishes consent and validated endpoints across the two readiness components; u[1] mining captures real-world signal slowly from siloed states but converts signal to loop and feeds a running loop; u[2] bridge converts captured signal into a perpetual evidence loop only when readiness supports it; u[0] siloed handoff preserves a low-cost baseline through existing channels but decays signals and loops.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M16.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_loop_stage=HiddenStateFactor0
s_readiness=HiddenStateFactor1
o_evidence=ObservationModality0
o_dataflow=ObservationModality1
u=Action
A_evidence=LikelihoodMatrixModality0
A_dataflow=LikelihoodMatrixModality1
B_loop_stage=TransitionMatrixFactor0
B_readiness=TransitionMatrixFactor1
C_evidence=PreferenceModality0
C_dataflow=PreferenceModality1
D_loop_stage=PriorFactor0
D_readiness=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_loop_stage: action_next_state_previous_state
b_tensor_order_readiness: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Phase-Infinity Evidence Loop v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M16; illustrative model, not an empirical forecast.

## Signature

pending
