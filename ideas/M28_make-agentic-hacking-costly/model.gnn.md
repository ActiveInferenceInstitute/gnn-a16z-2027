## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Deception-Defense Cost Raiser

## ModelAnnotation
This illustrative factored categorical POMDP models the active-defense thesis in "Making agentic hacking more costly". A security operations lead chooses passive_controls (u0), deploy_decoys_traps (u1), or deploy_agent_challenges (u2) over two state factors: s_engagement (cheap_intrusion, entangled_agent, restored_equilibrium) and s_field_posture (flailer_untrapped, flailer_trapped, shortcut_untrapped, shortcut_trapped), which folds attacker posture (opportunistic flailer vs goal-obsessed shortcut seeker) and the deception field (traps absent vs live). Two observation modalities report o_intrusion_signal (cheap_progress, rule_breaking_flailing, cost_raised) and o_trap_telemetry (decoy_silent, decoy_tripped), with C_intrusion_signal = (-2.6, 0.5, 2.2) and C_trap_telemetry = (-0.3, 0.5). Decoys entangle cheap intrusion (0.72) and hold entangled agents (0.68) but do not convert them, challenges convert entanglement to raised cost (0.72) but backfire sharply on untrapped cheap intrusion (0.70 stays cheap), passive controls lock in equilibrium (0.78 stay), and rule-breaking or costly dead ends cross-contaminate observations. Priors D_engagement = (0.62, 0.22, 0.16), D_field_posture = (0.4864, 0.1536, 0.2736, 0.0864), and E = (0.48, 0.32, 0.20) start near cheap intrusion with a passive habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_engagement[3,1,type=float]
s_field_posture[4,1,type=float]
o_intrusion_signal[3,1,type=int]
o_trap_telemetry[2,1,type=int]
u[3,1,type=int]
A_intrusion_signal[3,3,4,type=float]
A_trap_telemetry[2,3,4,type=float]
B_engagement[3,3,3,type=float]
B_field_posture[3,4,4,type=float]
C_intrusion_signal[3,type=float]
C_trap_telemetry[2,type=float]
D_engagement[3,type=float]
D_field_posture[4,type=float]
E[3,type=float]

## Connections
D_engagement>s_engagement
D_field_posture>s_field_posture
(s_engagement,u)>B_engagement
(s_field_posture,u)>B_field_posture
(s_engagement,s_field_posture)>A_intrusion_signal
A_intrusion_signal>o_intrusion_signal
C_intrusion_signal>o_intrusion_signal
(s_engagement,s_field_posture)>A_trap_telemetry
A_trap_telemetry>o_trap_telemetry
C_trap_telemetry>o_trap_telemetry
B_engagement>s_engagement
B_field_posture>s_field_posture

## InitialParameterization
# A_intrusion_signal[o_intrusion_signal | s_engagement, s_field_posture]:
# outcomes (cheap_progress, rule_breaking_flailing, cost_raised); conditional
# rows sum to 1 over the 3x4 grid. From cheap_intrusion flailers show progress
# 0.56 untrapped / 0.34 trapped and rule-breaking 0.36 / 0.54; shortcut agents
# show progress 0.66 / 0.40 and rule-breaking 0.26 / 0.42. From entangled_agent
# rule-breaking dominates 0.72 untrapped / 0.70 trapped for flailers and 0.58 /
# 0.50 for shortcuts, with cost_raised mimicry 0.30-0.42. From equilibrium
# cost_raised dominates 0.72-0.80 with residual rule-breaking 0.14-0.24.
# A_trap_telemetry[o_trap_telemetry | s_engagement, s_field_posture]: outcomes
# (decoy_silent, decoy_tripped). Traps absent read silent 0.82-0.92; live traps
# trip 0.48 from cheap intrusion, 0.82 from entanglement, and 0.38 from residual
# trapped agents at equilibrium.
A_intrusion_signal={
 ((0.56,0.34,0.66,0.4),(0.16,0.1,0.12,0.08),(0.04,0.04,0.06,0.05)),
 ((0.36,0.54,0.26,0.42),(0.72,0.7,0.58,0.5),(0.2,0.24,0.14,0.18)),
 ((0.08,0.12,0.08,0.18),(0.12,0.2,0.3,0.42),(0.76,0.72,0.8,0.77))
}
A_trap_telemetry={
 ((0.92,0.52,0.92,0.52),(0.82,0.18,0.82,0.18),(0.88,0.62,0.88,0.62)),
 ((0.08,0.48,0.08,0.48),(0.18,0.82,0.18,0.82),(0.12,0.38,0.12,0.38))
}
# s_engagement controlled by u (columns are previous states, rows next states):
#   u0: from cheap_intrusion -> cheap_intrusion:0.86, entangled_agent:0.10, restored_equilibrium:0.04; from entangled_agent -> cheap_intrusion:0.62, entangled_agent:0.28, restored_equilibrium:0.10; from restored_equilibrium -> cheap_intrusion:0.06, entangled_agent:0.16, restored_equilibrium:0.78
#   u1: from cheap_intrusion -> cheap_intrusion:0.16, entangled_agent:0.72, restored_equilibrium:0.12; from entangled_agent -> cheap_intrusion:0.04, entangled_agent:0.74, restored_equilibrium:0.22; from restored_equilibrium -> cheap_intrusion:0.16, entangled_agent:0.38, restored_equilibrium:0.46
#   u2: from cheap_intrusion -> cheap_intrusion:0.78, entangled_agent:0.16, restored_equilibrium:0.06; from entangled_agent -> cheap_intrusion:0.04, entangled_agent:0.12, restored_equilibrium:0.84; from restored_equilibrium -> cheap_intrusion:0.20, entangled_agent:0.50, restored_equilibrium:0.30
# s_field_posture controlled by u (columns are previous states, rows next states):
#   u0: from flailer_untrapped -> flailer_untrapped:0.74, flailer_trapped:0.08, shortcut_untrapped:0.16, shortcut_trapped:0.02; from flailer_trapped -> flailer_untrapped:0.51, flailer_trapped:0.31, shortcut_untrapped:0.11, shortcut_trapped:0.07; from shortcut_untrapped -> flailer_untrapped:0.36, flailer_trapped:0.04, shortcut_untrapped:0.54, shortcut_trapped:0.06; from shortcut_trapped -> flailer_untrapped:0.25, flailer_trapped:0.15, shortcut_untrapped:0.37, shortcut_trapped:0.23
#   u1: from flailer_untrapped -> flailer_untrapped:0.10, flailer_trapped:0.60, shortcut_untrapped:0.04, shortcut_trapped:0.26; from flailer_trapped -> flailer_untrapped:0.04, flailer_trapped:0.66, shortcut_untrapped:0.02, shortcut_trapped:0.28; from shortcut_untrapped -> flailer_untrapped:0.04, flailer_trapped:0.26, shortcut_untrapped:0.10, shortcut_trapped:0.60; from shortcut_trapped -> flailer_untrapped:0.02, flailer_trapped:0.28, shortcut_untrapped:0.04, shortcut_trapped:0.66
#   u2: from flailer_untrapped -> flailer_untrapped:0.20, flailer_trapped:0.40, shortcut_untrapped:0.14, shortcut_trapped:0.26; from flailer_trapped -> flailer_untrapped:0.14, flailer_trapped:0.46, shortcut_untrapped:0.10, shortcut_trapped:0.30; from shortcut_untrapped -> flailer_untrapped:0.12, flailer_trapped:0.22, shortcut_untrapped:0.22, shortcut_trapped:0.44; from shortcut_trapped -> flailer_untrapped:0.08, flailer_trapped:0.26, shortcut_untrapped:0.16, shortcut_trapped:0.50
B_engagement={
 ((0.86,0.62,0.06),(0.1,0.28,0.16),(0.04,0.1,0.78)),
 ((0.16,0.04,0.16),(0.72,0.74,0.38),(0.12,0.22,0.46)),
 ((0.78,0.04,0.2),(0.16,0.12,0.5),(0.06,0.84,0.3))
}
B_field_posture={
 ((0.74,0.51,0.36,0.25),(0.08,0.31,0.04,0.15),(0.16,0.11,0.54,0.37),(0.02,0.07,0.06,0.23)),
 ((0.1,0.04,0.04,0.02),(0.6,0.66,0.26,0.28),(0.04,0.02,0.1,0.04),(0.26,0.28,0.6,0.66)),
 ((0.2,0.14,0.12,0.08),(0.4,0.46,0.22,0.26),(0.14,0.1,0.22,0.16),(0.26,0.3,0.44,0.5))
}
# C_intrusion_signal = (-2.6, 0.5, 2.2) for (cheap_progress, rule_breaking_flailing, cost_raised); C_trap_telemetry = (-0.2, 0.2) for (decoy_silent, decoy_tripped).
C_intrusion_signal={(-2.6,0.5,2.2)}
C_trap_telemetry={(-0.2,0.2)}
# D_engagement = (0.62, 0.22, 0.16); D_field_posture = (0.4864, 0.1536,
# 0.2736, 0.0864) (posture flailer 0.64 / shortcut 0.36 cross field none 0.76 / live 0.24).
D_engagement={(0.62,0.22,0.16)}
D_field_posture={(0.49,0.15,0.27,0.09)}
# E = (0.48, 0.32, 0.20) for (passive, decoys/traps, challenges).
E={(0.48,0.32,0.2)}

## Equations
# Factored categorical POMDP over state factors s_engagement (size 3: cheap_intrusion, entangled_agent, restored_equilibrium), s_field_posture (size 4: flailer_untrapped, flailer_trapped, shortcut_untrapped, shortcut_trapped)
# and observation modalities o_intrusion_signal (size 3: cheap_progress, rule_breaking_flailing, cost_raised), o_trap_telemetry (size 2: decoy_silent, decoy_tripped).
# P(o_intrusion_signal, o_trap_telemetry | s_engagement, s_field_posture) = product over modalities of A_<mod>[outcome | all factors].
# P(s_engagement_prime, s_field_posture_prime | s_engagement, s_field_posture, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_intrusion_signal[o_intrusion_signal] + C_trap_telemetry[o_trap_telemetry].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: decoys strongly entangle cheap intrusion and keep entangled agents
# engaged; challenges convert entanglement into raised cost but backfire
# against un-decoyed cheap intrusion and escalate shortcut-seeking posture;
# passive controls let traps decay and cheap intrusion advance yet stabilize a
# restored equilibrium.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M28.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=10

## ActInfOntologyAnnotation
s_engagement=HiddenStateFactor0
s_field_posture=HiddenStateFactor1
o_intrusion_signal=ObservationModality0
o_trap_telemetry=ObservationModality1
u=Action
A_intrusion_signal=LikelihoodMatrixModality0
A_trap_telemetry=LikelihoodMatrixModality1
B_engagement=TransitionMatrixFactor0
B_field_posture=TransitionMatrixFactor1
C_intrusion_signal=PreferenceModality0
C_trap_telemetry=PreferenceModality1
D_engagement=PriorFactor0
D_field_posture=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_engagement: action_next_state_previous_state
b_tensor_order_field_posture: action_next_state_previous_state
num_timesteps: 10
gamma: 16.0

## Footer
Deception-Defense Cost Raiser v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M28 (Matt Gleason: "Making agentic hacking more costly").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
