# GNN Model: Frontier-Task Swarm Allocator

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

A categorical Active Inference model of Andrew Tretyakov's frontier-swarm thesis, in which the decision maker is an engineering lead or orchestrator deciding how many agents to assign to a task. Hidden state s[0] is a routine task within reliable single-agent capability, s[1] is a near-frontier task at the edge of a single agent, and s[2] is a frontier task beyond single-agent reach; observations o[0] are clean single-agent success, o[1] are partial progress or small-team gain, and o[2] are repeated single-agent failure. Actions u[0] assign a single agent, u[1] a small coordinated swarm, and u[2] a large coordinated swarm. Frontier difficulty leaves a sharper repeated-failure signature (o[2] 0.62 in s2) while luck and noisy partial progress still blur the boundary with near-frontier work (o[2] 0.18 and o[0] 0.24 in s1). Progress signals are noisy: a capable single agent sometimes solves near-frontier or even frontier work cleanly, while partial progress appears across all difficulty levels and over-provisioning a large swarm on routine work creates coordination churn that makes the task look harder. The log-preference vector C = (2.1, 0.75, -1.65) favors clean resolution over partial progress and penalizes repeated failure, the prior D = (0.10, 0.16, 0.74) weights frontier work heavily because the allocator is invoked when a swarm deployment is under consideration, and the habit prior E = (0.28, 0.32, 0.40) tilts toward the ambitious large swarm; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions), o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn)
D[3,1,type=float]       # Prior over initial hidden states: s[0]=routine/solved task within reliable single-agent capability, s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire
E[3,type=float]         # Habit prior over actions: u[0]=assign one agent for lowest coordination cost and latency, u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work
s[3,1,type=float]       # Current hidden-state belief over s[0]=routine/solved task within reliable single-agent capability, s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions), o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn)
u[1,type=int]           # Chosen action index: u[0]=assign one agent for lowest coordination cost and latency, u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work
π[3,type=float]         # Policy over the three actions u[0..2]
G[π,type=float]         # Expected free energy per policy
t[1,type=int]           # Discrete time step

## Connections

D>s
s-A
A-o
s>s_prime
s-B
C>G
E>π
G>π
π>u
B>u
u>s_prime

## InitialParameterization

# A: P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=clean single-agent success, o[1]=partial progress or small-team gain, o[2]=repeated single-agent failure.
# A single agent sometimes solves near-frontier work cleanly (o[0] 0.24 in s1) and rarely cracks
# frontier work by luck (o[0] 0.06 in s2). Partial progress is noisy everywhere (0.23/0.58/0.32),
# while repeated failure is rare on routine work (0.05) but common at the frontier (0.62) and
# still possible on near-frontier tasks (0.18).
A={
  (0.72, 0.24, 0.06),
  (0.23, 0.58, 0.32),
  (0.05, 0.18, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=routine, s[1]=near-frontier, s[2]=frontier (or coordination quagmire if over-provisioned).
# u[0] single agent: solves routine s0 (s0 0.78, s1 0.18, s2 0.04), stalls near-frontier s1
#   (s1 0.76, s2 0.18), and leaves frontier s2 unresolved (s2 0.82, s1 0.16).
# u[1] small coordinated swarm: adds mild churn from routine s0 (s1 0.62, s0 0.24, s2 0.14),
#   cracks near-frontier s1 (s0 0.68, s1 0.24, s2 0.08), and makes strong partial progress from
#   frontier s2 (s1 0.78, s0 0.14, s2 0.08).
# u[2] large coordinated swarm: over-provisions routine s0 into a coordination quagmire (s2 0.68,
#   s1 0.26, s0 0.06), over-provisions near-frontier s1 (s2 0.36, s1 0.44, s0 0.20),
#   and cracks frontier s2 into manageable work (s0 0.56, s1 0.38, s2 0.06).
B={
  ( (0.78, 0.06, 0.02),
    (0.18, 0.76, 0.16),
    (0.04, 0.18, 0.82) ),
  ( (0.24, 0.68, 0.14),
    (0.62, 0.24, 0.78),
    (0.14, 0.08, 0.08) ),
  ( (0.06, 0.20, 0.56),
    (0.26, 0.44, 0.38),
    (0.68, 0.36, 0.06) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(2.10, 0.75, -1.65)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.10, 0.16, 0.74)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.28, 0.32, 0.40)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions),
# o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn); s[0]=routine/solved task within reliable single-agent capability,
# s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=assign one agent for lowest coordination cost and latency,
# u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = 2.10 q(o0 | u) + 0.75 q(o1 | u) + -1.65 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.28, 0.32, 0.40)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: single agent u[0] owns routine s[0]; small swarm u[1] right-sizes near-frontier s[1]
# and makes partial progress on frontier s[2]; large swarm u[2] owns frontier s[2] but
# over-provisions routine and near-frontier tasks into coordination churn.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M13.json and the manuscript table.


## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ActInfOntologyAnnotation

A=LikelihoodMatrix
B=TransitionMatrix
C=LogPreferenceVector
D=PriorOverHiddenStates
E=Habit
G=ExpectedFreeEnergy
s=HiddenState
s_prime=NextHiddenState
o=Observation
π=PolicyVector
u=Action
t=Time

## ModelParameters

# B stores action slices with rows = next states and columns = previous states.
b_tensor_order: action_next_state_previous_state

num_hidden_states: 3
num_obs: 3
num_actions: 3
num_timesteps: 12
gamma: 16.0

## Footer

Frontier-Task Swarm Allocator v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M13 (Andrew Tretyakov, Frontier: "A swarm will be useful only at the frontier").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
