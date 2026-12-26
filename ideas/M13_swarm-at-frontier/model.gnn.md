## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

A factored categorical Active Inference model of Andrew Tretyakov's frontier-swarm thesis, in which an engineering lead or orchestrator chooses how many agents to assign to a task. State factor s_difficulty distinguishes routine, near_frontier, and frontier work while s_coordination distinguishes ad_hoc teams from a shared_substrate such as a common blackboard or database; coordination and task difficulty evolve semi-independently and over-provisioning can turn routine work into frontier-like churn. Modalities o_progress (clean_success, partial_progress, repeated_failure) and o_overhead (low_churn, high_churn) provide noisy progress and coordination-overhead readouts; clean success can occur by luck near the frontier and high churn can appear even from routine ad hoc work. Actions are u[0] Single agent, u[1] Small swarm, and u[2] Large swarm. Log-preferences C_progress = (2.1, 0.75, -1.65) and C_overhead = (-0.5, 0.5) reward clean low-churn resolution and penalize repeated failure or high churn, with D_difficulty = (0.10, 0.16, 0.74), D_coordination = (0.72, 0.28), and habit E = (0.28, 0.32, 0.40) weighting frontier work and tilting toward large swarms; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_difficulty[3,1,type=float]
s_coordination[2,1,type=float]
o_progress[3,1,type=int]
o_overhead[2,1,type=int]
u[3,1,type=int]
A_progress[3,3,2,type=float]
A_overhead[2,3,2,type=float]
B_difficulty[3,3,3,type=float]
B_coordination[3,2,2,type=float]
C_progress[3,type=float]
C_overhead[2,type=float]
D_difficulty[3,type=float]
D_coordination[2,type=float]
E[3,type=float]

## Connections

D_difficulty>s_difficulty
(s_difficulty,u)>B_difficulty
B_difficulty>s_difficulty
D_coordination>s_coordination
(s_coordination,u)>B_coordination
B_coordination>s_coordination
(s_difficulty,s_coordination)>A_progress
A_progress>o_progress
C_progress>o_progress
(s_difficulty,s_coordination)>A_overhead
A_overhead>o_overhead
C_overhead>o_overhead

## InitialParameterization

# A_progress[outcome, s_difficulty, s_coordination]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Routine work mostly shows clean_success (0.72-0.78), near_frontier shows partial_progress 0.55-0.56 with clean_success 0.16-0.27 and failure 0.18-0.24, and frontier shows repeated_failure 0.55-0.66 with partial_progress 0.29-0.37; shared_substrate shifts probabilities modestly toward cleaner progress but does not erase difficulty.
A_progress={
 ((0.720, 0.780), (0.200, 0.270), (0.050, 0.080)),
 ((0.210, 0.160), (0.560, 0.550), (0.290, 0.370)),
 ((0.070, 0.060), (0.240, 0.180), (0.660, 0.550))
}

# A_overhead[outcome, s_difficulty, s_coordination]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Low_churn falls from routine shared (0.84) to frontier ad hoc (0.34), while high_churn is 0.66 at frontier/ad_hoc; coupling ambiguity remains because routine ad hoc also shows high_churn 0.30 and frontier shared can still look low_churn 0.56.
A_overhead={
 ((0.700, 0.840), (0.500, 0.700), (0.340, 0.560)),
 ((0.300, 0.160), (0.500, 0.300), (0.660, 0.440))
}

# B_difficulty[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: routine, near_frontier, frontier.
# Domain reading: Single agent solves routine (routine->routine 0.68, but some progression to near_frontier 0.22) and stalls near/frontier (near->near 0.68, frontier->frontier 0.80); small swarm cracks near_frontier strongly (routine 0.72, near stay 0.22) and makes partial progress on frontier (near 0.66); large swarm cracks frontier (routine 0.54, near 0.34) but over-provisions routine into frontier churn (frontier 0.62).
B_difficulty={
 ((0.680, 0.180, 0.040),(0.220, 0.680, 0.160),(0.100, 0.140, 0.800)),
 ((0.420, 0.720, 0.100),(0.460, 0.220, 0.660),(0.120, 0.060, 0.240)),
 ((0.120, 0.140, 0.540),(0.260, 0.360, 0.340),(0.620, 0.500, 0.120))
}

# B_coordination[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: ad_hoc, shared_substrate.
# Domain reading: Single agent lets shared_substrate decay (ad_hoc->shared 0.14, shared->shared 0.28); small swarm supports moderate shared coordination (0.42/0.70); large swarm reinforces shared substrate best (0.36/0.86) but still leaves ad hoc teams ad hoc 0.64.
B_coordination={
 ((0.860, 0.720),(0.140, 0.280)),
 ((0.580, 0.300),(0.420, 0.700)),
 ((0.640, 0.140),(0.360, 0.860))
}

# C_progress[outcome] log-preferences over clean_success, partial_progress, repeated_failure.
C_progress={(2.100, 0.750, -1.650)}

# C_overhead[outcome] log-preferences over low_churn, high_churn.
C_overhead={(-0.500, 0.500)}

# D_difficulty[state] prior over routine, near_frontier, frontier.
D_difficulty={(0.100, 0.160, 0.740)}

# D_coordination[state] prior over ad_hoc, shared_substrate.
D_coordination={(0.720, 0.280)}

# E[action] habit prior over Single agent, Small swarm, Large swarm.
E={(0.280, 0.320, 0.400)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_difficulty, s_coordination) and joint observation o = (o_progress, o_overhead).
# Generative factorization: P(o | s) = A_progress[o_progress | s_difficulty,s_coordination] * A_overhead[o_overhead | s_difficulty,s_coordination].
# Action-conditioned transitions: P(s' | s, u) = B_difficulty[s_difficulty' | s_difficulty, u] * B_coordination[s_coordination' | s_coordination, u].
# Observation log-preference (additive across modalities): C(o) = C_progress[o_progress] + C_overhead[o_overhead], with C_progress = {(2.100, 0.750, -1.650)}; C_overhead = {(-0.500, 0.500)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.280, 0.320, 0.400)} and gamma = 16.
# Mechanism: u[0] single agent owns routine work but stalls near-frontier/frontier work; u[1] small swarm cracks near-frontier and makes partial progress on frontier; u[2] large swarm cracks coordinated frontier work but over-provisions routine/near-frontier work into churn, with shared_substrate modulating overhead observations and persistence.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M13.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_difficulty=HiddenStateFactor0
s_coordination=HiddenStateFactor1
o_progress=ObservationModality0
o_overhead=ObservationModality1
u=Action
A_progress=LikelihoodMatrixModality0
A_overhead=LikelihoodMatrixModality1
B_difficulty=TransitionMatrixFactor0
B_coordination=TransitionMatrixFactor1
C_progress=PreferenceModality0
C_overhead=PreferenceModality1
D_difficulty=PriorFactor0
D_coordination=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_difficulty: action_next_state_previous_state
b_tensor_order_coordination: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Frontier-Task Swarm Allocator v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M13; illustrative model, not an empirical forecast.

## Signature

pending
