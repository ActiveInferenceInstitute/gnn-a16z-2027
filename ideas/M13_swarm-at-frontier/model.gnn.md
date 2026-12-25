# GNN Model: Frontier-Task Swarm Allocator

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

A compact categorical Active Inference model of the frontier-swarm thesis in "A swarm will be useful only at the frontier". The decision maker is an engineering lead or orchestrator deciding how many agents to assign to a task. Hidden state s is the task's position relative to the current model frontier: s[0] routine and safely single-agent solvable, s[1] near-frontier where a small coordinated team helps, and s[2] frontier work beyond single-agent reach. Observations o are noisy readouts of that position: o[0] clean single-agent success, o[1] partial progress or small-team gain, and o[2] repeated single-agent failure. Actions u are u[0] assign a single agent, u[1] assign a small coordinated swarm, and u[2] assign a large coordinated swarm. Because the true task position is not directly observed, the orchestrator must infer it from progress signals and match allocation size to the inferred state; C prefers efficient resolution (o[0] > o[1] > o[2]), D places most prior mass on near-frontier and frontier tasks, and B makes the right-sized allocation advance the task while over- or under-provisioning stalls it. The intended adaptive policy is state-contingent: single agent on routine work, small swarm near the frontier, and large swarm on frontier work. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=clean single-agent success, o[1]=partial progress/small-team gain, o[2]=repeated failure; cols s[0]=routine, s[1]=near-frontier, s[2]=frontier
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=single agent, u[1]=small swarm, u[2]=large swarm
C[3,type=float]         # Log-preference over o: o[0] best, o[1] next, o[2] worst
D[3,1,type=float]       # Prior over s[0]=routine, s[1]=near-frontier, s[2]=frontier
E[3,type=float]         # Habit prior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm
s[3,1,type=float]       # Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure
u[1,type=int]           # Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm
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

# A: noisy readout of task position relative to the frontier; columns are P(o | s) and sum to 1.
# Columns: s[0]=routine, s[1]=near-frontier, s[2]=frontier. Rows: o[0]=clean success, o[1]=partial progress, o[2]=repeated failure.
A={
  (0.86, 0.14, 0.04),
  (0.11, 0.72, 0.15),
  (0.03, 0.14, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Action u[0] = single agent: holds routine work, barely dents near-frontier or frontier tasks.
# Action u[1] = small coordinated swarm: moves near-frontier tasks toward routine and makes partial frontier progress.
# Action u[2] = large coordinated swarm: resolves frontier tasks, but adds coordination overhead on routine work and can confuse near-frontier tasks.
B={
  ( (0.90, 0.15, 0.05),
    (0.07, 0.60, 0.15),
    (0.03, 0.25, 0.80) ),
  ( (0.65, 0.60, 0.10),
    (0.30, 0.33, 0.50),
    (0.05, 0.07, 0.40) ),
  ( (0.35, 0.25, 0.65),
    (0.45, 0.30, 0.25),
    (0.20, 0.45, 0.10) )
}

# C: log preferences that favor efficient task resolution: o[2] < o[1] < o[0].
C={(2.1, 0.3, -1.7)}

# D: prior over task position, putting most mass on near-frontier and frontier work.
D={(0.30, 0.35, 0.35)}

# E: near-uniform habit across allocation sizes.
E={(0.34, 0.33, 0.33)}

## Equations

# Generative model for the frontier-task allocator:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=routine, s[1]=near-frontier, s[2]=frontier to o[0..2];
# B[u, s', s] = P(s' | s, u) encodes allocation outcomes for u[0]=single agent, u[1]=small swarm, u[2]=large swarm.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 convention);
# policy posterior q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# The pragmatic term favors allocations that resolve the task; the epistemic term favors allocations whose outcomes
# most sharply reveal whether the task is routine, near-frontier, or frontier.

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

Frontier-Task Swarm Allocator v2 - v2 Active Inference refinement of a16z Big Ideas 2027 idea M13 (Andrew Tretyakov: "A swarm will be useful only at the frontier").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
