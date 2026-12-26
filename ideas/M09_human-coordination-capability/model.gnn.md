## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A factored categorical Active Inference model of Anish Acharya's thesis that human coordination becomes a model capability, in which the decision maker is an enterprise change agent pursuing a long-horizon reorganization. State factor s_coordination has levels blocked, human_brokered, and diffusing, coupled with incentive factor s_incentive (misaligned/aligned) so adoption can fail even when meetings happen. Observation modality o_progress reports stalled, responsive, or adopting signals while o_access reports denied or granted authority/access across all state combinations; responsive meetings are deliberately weak evidence and diffusing organizations can still produce stalled readouts when credit disputes reopen. Actions are u[0] Phone authority (comp-plan and access escalation), u[1] Build coalition (access requests and meetings), and u[2] Swarm diffusion (parallel outreach). Log-preferences C_progress = (-2.2, 0.15, 2.35) and C_access = (-0.5, 0.4) reward aligned adoption plus granted access, while prior D_coordination = (0.60, 0.26, 0.14), D_incentive = (0.72, 0.28), and habit E = (0.38, 0.42, 0.20) start mostly blocked and misaligned with a preference for familiar coalition meetings; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_coordination[3,1,type=float]
s_incentive[2,1,type=float]
o_progress[3,1,type=int]
o_access[2,1,type=int]
u[3,1,type=int]
A_progress[3,3,2,type=float]
A_access[2,3,2,type=float]
B_coordination[3,3,3,type=float]
B_incentive[3,2,2,type=float]
C_progress[3,type=float]
C_access[2,type=float]
D_coordination[3,type=float]
D_incentive[2,type=float]
E[3,type=float]

## Connections

D_coordination>s_coordination
(s_coordination,u)>B_coordination
B_coordination>s_coordination
D_incentive>s_incentive
(s_incentive,u)>B_incentive
B_incentive>s_incentive
(s_coordination,s_incentive)>A_progress
A_progress>o_progress
C_progress>o_progress
(s_coordination,s_incentive)>A_access
A_access>o_access
C_access>o_access

## InitialParameterization

# A_progress[outcome, s_coordination, s_incentive]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Outcome stalled dominates blocked coordination (0.72/0.56 across incentive levels), responsive peaks when brokered (0.52/0.46), and adopting peaks only when diffusing with aligned incentives (0.74), while misaligned diffusion still leaks stalled readouts (0.26).
A_progress={
 ((0.720, 0.560), (0.340, 0.180), (0.260, 0.060)),
 ((0.240, 0.360), (0.520, 0.460), (0.360, 0.200)),
 ((0.040, 0.080), (0.140, 0.360), (0.380, 0.740))
}

# A_access[outcome, s_coordination, s_incentive]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Denied is frequent when blocked and misaligned (0.86) while granted is frequent only under aligned diffusion (0.88); access is an asymmetric noisy signal because swapped alignment or brokering can grant access before true adoption (0.50-0.58) and aligned blocked work is still denied 0.68.
A_access={
 ((0.860, 0.680), (0.500, 0.260), (0.420, 0.120)),
 ((0.140, 0.320), (0.500, 0.740), (0.580, 0.880))
}

# B_coordination[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: blocked, human_brokered, diffusing.
# Domain reading: Action u[0] Phone authority unlocks blocked states strongly (s1=0.54, s2=0.22) but interrupts diffusing work (s0=0.14); u[1] Build coalition is slow from blocked (s0=0.52) and strongest brokered-to-diffusing (s2=0.58); u[2] Swarm diffusion backfires from blocked (s0=0.58) and best sustains diffusion (s2=0.72).
B_coordination={
 ((0.240, 0.100, 0.140),(0.540, 0.420, 0.380),(0.220, 0.480, 0.480)),
 ((0.520, 0.080, 0.180),(0.380, 0.340, 0.360),(0.100, 0.580, 0.460)),
 ((0.580, 0.120, 0.080),(0.260, 0.320, 0.200),(0.160, 0.560, 0.720))
}

# B_incentive[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: misaligned, aligned.
# Domain reading: Action u[0] Phone authority aligns misaligned incentives most strongly (0.64, vs 0.46 for coalition and 0.42 for swarm), reflecting that only the human with authority can change comp or credit rules; coalition reinforces aligned incentives (0.88) while swarm outreach from misaligned incentives can entrench them (0.42 aligned).
B_incentive={
 ((0.360, 0.220),(0.640, 0.780)),
 ((0.540, 0.120),(0.460, 0.880)),
 ((0.580, 0.300),(0.420, 0.700))
}

# C_progress[outcome] log-preferences over stalled, responsive, adopting.
C_progress={(-2.200, 0.150, 2.350)}

# C_access[outcome] log-preferences over denied, granted.
C_access={(-0.500, 0.400)}

# D_coordination[state] prior over blocked, human_brokered, diffusing.
D_coordination={(0.600, 0.260, 0.140)}

# D_incentive[state] prior over misaligned, aligned.
D_incentive={(0.720, 0.280)}

# E[action] habit prior over Phone authority, Build coalition, Swarm diffusion.
E={(0.380, 0.420, 0.200)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_coordination, s_incentive) and joint observation o = (o_progress, o_access).
# Generative factorization: P(o | s) = A_progress[o_progress | s_coordination,s_incentive] * A_access[o_access | s_coordination,s_incentive].
# Action-conditioned transitions: P(s' | s, u) = B_coordination[s_coordination' | s_coordination, u] * B_incentive[s_incentive' | s_incentive, u].
# Observation log-preference (additive across modalities): C(o) = C_progress[o_progress] + C_access[o_access], with C_progress = {(-2.200, 0.150, 2.350)}; C_access = {(-0.500, 0.400)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.380, 0.420, 0.200)} and gamma = 16.
# Mechanism: u[0] authority escalation and u[1] coalition building jointly move s_coordination and s_incentive with side effects (calls interrupt diffusion; meetings stall from blocked starts), while u[2] swarm diffusion pays off only from brokered/aligned states and backfires against blocked/misaligned states.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M09.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_coordination=HiddenStateFactor0
s_incentive=HiddenStateFactor1
o_progress=ObservationModality0
o_access=ObservationModality1
u=Action
A_progress=LikelihoodMatrixModality0
A_access=LikelihoodMatrixModality1
B_coordination=TransitionMatrixFactor0
B_incentive=TransitionMatrixFactor1
C_progress=PreferenceModality0
C_access=PreferenceModality1
D_coordination=PriorFactor0
D_incentive=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_coordination: action_next_state_previous_state
b_tensor_order_incentive: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Coordination-Aware Change Agent v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M09; illustrative model, not an empirical forecast.

## Signature

pending
