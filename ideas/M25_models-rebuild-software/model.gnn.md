## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Specification-First Software Rebuild

## ModelAnnotation
This illustrative factored categorical POMDP formalizes the rebuild thesis in "The models that broke our software will rebuild it". A security engineering lead chooses among patch_vulnerabilities (u0), rebuild_from_formal_spec (u1), and design_isolation (u2) over two state factors: s_repair with levels legacy_code, proven_rebuild, isolated_boundary, and s_context with levels app_quiet, app_attacked, infra_quiet, infra_attacked (cross-product of application vs critical-infrastructure layer and dormant vs active threat). Two observation modalities report o_security_signal (exposure_event, containment_holding, proof_passes) and o_service_state (service_disrupted, service_available), with C_security_signal = (-2.6, 0.4, 2.4) and C_service_state = (-0.8, 0.4). The factorized likelihood encodes false containment from segmented legacy (0.28 in infra_quiet), wrapper proofs from isolated systems (0.16-0.22), and residual exposure under attack (0.26); B_repair and B_context make patching sustain or churn proofs and erode isolation, rebuilding convert legacy to proof while risking isolated systems, and isolation wrap legacy while sustaining boundaries. The priors D_repair = (0.64, 0.14, 0.22), D_context = (0.44, 0.20, 0.24, 0.12), and E = (0.48, 0.30, 0.22) start near legacy code with a patch-first habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_repair[3,1,type=float]
s_context[4,1,type=float]
o_security_signal[3,1,type=int]
o_service_state[2,1,type=int]
u[3,1,type=int]
A_security_signal[3,3,4,type=float]
A_service_state[2,3,4,type=float]
B_repair[3,3,3,type=float]
B_context[3,4,4,type=float]
C_security_signal[3,type=float]
C_service_state[2,type=float]
D_repair[3,type=float]
D_context[4,type=float]
E[3,type=float]

## Connections
D_repair>s_repair
D_context>s_context
(s_repair,u)>B_repair
(s_context,u)>B_context
(s_repair,s_context)>A_security_signal
A_security_signal>o_security_signal
C_security_signal>o_security_signal
(s_repair,s_context)>A_service_state
A_service_state>o_service_state
C_service_state>o_service_state
B_repair>s_repair
B_context>s_context

## InitialParameterization
# A_security_signal[o_security_signal | s_repair, s_context]: outcomes
# (exposure_event, containment_holding, proof_passes). Every conditional over
# the 3x4 state grid sums to 1. Legacy code reads mostly exposure below, but
# segmentation leaks containment_holding (0.19 app_quiet, 0.28 infra_quiet) and
# shallow checks leak proof_passes (0.04-0.07). Proven rebuilds read proof
# (0.77-0.82 quiet) yet still expose residual bugs under active attack
# (0.24-0.28 exposure). Isolated boundaries read containment (0.60-0.72 quiet)
# but wrapper proofs leak (0.16-0.22) and active attacks leak exposure (0.26-0.30).
# A_service_state[o_service_state | s_repair, s_context]: outcomes
# (service_disrupted, service_available). Legacy code keeps service available
# most (0.86-0.92); proven rebuild and isolation on critical infrastructure
# (context infra_*) disrupt service more (disrupted 0.24-0.30).
A_security_signal={
 ((0.74,0.88,0.66,0.8),(0.06,0.24,0.09,0.28),(0.16,0.3,0.12,0.26)),
 ((0.19,0.08,0.28,0.14),(0.12,0.1,0.14,0.14),(0.62,0.52,0.72,0.6)),
 ((0.07,0.04,0.06,0.06),(0.82,0.66,0.77,0.58),(0.22,0.18,0.16,0.14))
}
A_service_state={
 ((0.08,0.08,0.14,0.14),(0.18,0.18,0.3,0.3),(0.16,0.16,0.24,0.24)),
 ((0.92,0.92,0.86,0.86),(0.82,0.82,0.7,0.7),(0.84,0.84,0.76,0.76))
}
# s_repair controlled by u (columns are previous states, rows next states):
#   u0: from vulnerable_legacy -> vulnerable_legacy:0.78, spec_proven_rebuild:0.12, isolated_boundary:0.10; from spec_proven_rebuild -> vulnerable_legacy:0.16, spec_proven_rebuild:0.76, isolated_boundary:0.08; from isolated_boundary -> vulnerable_legacy:0.54, spec_proven_rebuild:0.08, isolated_boundary:0.38
#   u1: from vulnerable_legacy -> vulnerable_legacy:0.28, spec_proven_rebuild:0.60, isolated_boundary:0.12; from spec_proven_rebuild -> vulnerable_legacy:0.32, spec_proven_rebuild:0.56, isolated_boundary:0.12; from isolated_boundary -> vulnerable_legacy:0.52, spec_proven_rebuild:0.12, isolated_boundary:0.36
#   u2: from vulnerable_legacy -> vulnerable_legacy:0.34, spec_proven_rebuild:0.10, isolated_boundary:0.56; from spec_proven_rebuild -> vulnerable_legacy:0.16, spec_proven_rebuild:0.66, isolated_boundary:0.18; from isolated_boundary -> vulnerable_legacy:0.12, spec_proven_rebuild:0.12, isolated_boundary:0.76
# s_context controlled by u (columns are previous states, rows next states):
#   u0: from app_quiet -> app_quiet:0.82, app_attacked:0.14, infra_quiet:0.03, infra_attacked:0.01; from app_attacked -> app_quiet:0.38, app_attacked:0.56, infra_quiet:0.04, infra_attacked:0.02; from infra_quiet -> app_quiet:0.02, app_attacked:0.01, infra_quiet:0.84, infra_attacked:0.13; from infra_attacked -> app_quiet:0.03, app_attacked:0.02, infra_quiet:0.38, infra_attacked:0.57
#   u1: from app_quiet -> app_quiet:0.66, app_attacked:0.30, infra_quiet:0.03, infra_attacked:0.01; from app_attacked -> app_quiet:0.34, app_attacked:0.60, infra_quiet:0.04, infra_attacked:0.02; from infra_quiet -> app_quiet:0.02, app_attacked:0.01, infra_quiet:0.66, infra_attacked:0.31; from infra_attacked -> app_quiet:0.03, app_attacked:0.02, infra_quiet:0.36, infra_attacked:0.59
#   u2: from app_quiet -> app_quiet:0.84, app_attacked:0.12, infra_quiet:0.03, infra_attacked:0.01; from app_attacked -> app_quiet:0.44, app_attacked:0.52, infra_quiet:0.03, infra_attacked:0.01; from infra_quiet -> app_quiet:0.02, app_attacked:0.01, infra_quiet:0.86, infra_attacked:0.11; from infra_attacked -> app_quiet:0.03, app_attacked:0.02, infra_quiet:0.44, infra_attacked:0.51
B_repair={
 ((0.78,0.16,0.54),(0.12,0.76,0.08),(0.1,0.08,0.38)),
 ((0.28,0.32,0.52),(0.6,0.56,0.12),(0.12,0.12,0.36)),
 ((0.34,0.16,0.12),(0.1,0.66,0.12),(0.56,0.18,0.76))
}
B_context={
 ((0.82,0.38,0.02,0.03),(0.14,0.56,0.01,0.02),(0.03,0.04,0.84,0.38),(0.01,0.02,0.13,0.57)),
 ((0.66,0.34,0.02,0.03),(0.3,0.6,0.01,0.02),(0.03,0.04,0.66,0.36),(0.01,0.02,0.31,0.59)),
 ((0.84,0.44,0.02,0.03),(0.12,0.52,0.01,0.02),(0.03,0.03,0.86,0.44),(0.01,0.01,0.11,0.51))
}
# C_security_signal = (-2.6, 0.40, 2.4) for (exposure_event, containment_holding,
# proof_passes); C_service_state = (-0.8, 0.4) for (service_disrupted,
# service_available). The renderer sums modality preferences for joint outcomes.
C_security_signal={(-2.6,0.4,2.4)}
C_service_state={(-0.8,0.4)}
# D_repair = (0.64, 0.14, 0.22) and D_context = (0.44, 0.20, 0.24, 0.12);
# factor priors compose into the joint distribution over 12 joint states.
D_repair={(0.64,0.14,0.22)}
D_context={(0.44,0.2,0.24,0.12)}
# E = (0.48, 0.30, 0.22) for actions (patch, rebuild, isolation).
E={(0.48,0.3,0.22)}

## Equations
# Factored categorical POMDP over state factors s_repair (size 3: vulnerable_legacy, spec_proven_rebuild, isolated_boundary), s_context (size 4: app_quiet, app_attacked, infra_quiet, infra_attacked)
# and observation modalities o_security_signal (size 3: exposure_event, containment_holding, proof_passes), o_service_state (size 2: service_disrupted, service_available).
# P(o_security_signal, o_service_state | s_repair, s_context) = product over modalities of A_<mod>[outcome | all factors].
# P(s_repair_prime, s_context_prime | s_repair, s_context, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_security_signal[o_security_signal] + C_service_state[o_service_state].
# Belief q_t over the 12 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: patching is the sustaining move on a proven component but churns
# proofs and erodes isolation on un-patchable systems; rebuilding converts
# legacy code into proof but churns proven code and can collapse isolated
# infrastructure; isolation is the terminal posture for un-upgradable systems.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M25.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_repair=HiddenStateFactor0
s_context=HiddenStateFactor1
o_security_signal=ObservationModality0
o_service_state=ObservationModality1
u=Action
A_security_signal=LikelihoodMatrixModality0
A_service_state=LikelihoodMatrixModality1
B_repair=TransitionMatrixFactor0
B_context=TransitionMatrixFactor1
C_security_signal=PreferenceModality0
C_service_state=PreferenceModality1
D_repair=PriorFactor0
D_context=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_repair: action_next_state_previous_state
b_tensor_order_context: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Specification-First Software Rebuild v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M25 (Dan Boneh, Ittai Abraham: "The models that broke our software will rebuild it").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
