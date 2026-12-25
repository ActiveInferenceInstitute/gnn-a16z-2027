# GNN Model: Frontier-Task Swarm Allocator

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

A compact categorical Active Inference model of the frontier-swarm thesis in "A swarm will be useful only at the frontier". The decision maker is an engineering lead or orchestrator choosing how many agents to assign to the task in hand, and the hidden state s is that task's position relative to the current model frontier: s[0] routine and safely single-agent solvable, s[1] near-frontier where a small coordinated team helps, and s[2] frontier work beyond single-agent reach. Observations o are noisy progress readouts: o[0] clean single-agent success, o[1] partial progress or small-team gain, and o[2] repeated single-agent failure. Actions u are u[0] assign a single agent, u[1] assign a small coordinated swarm, and u[2] assign a large coordinated swarm. C prefers efficient resolution (o[0] > o[1] > o[2]), D keeps real uncertainty across all three positions with routine work the largest single share, and B is state-contingent: a single agent sustains routine work but barely moves near-frontier work, a small swarm pulls near-frontier work back into routine reach, and a large swarm cracks frontier work while adding churn to routine work. Because the true position is never observed directly, the orchestrator must infer it from progress signals and re-size its allocation as the belief changes. The intended adaptive policy alternates single-agent work on routine tasks with small-team work near the frontier and escalates to a large swarm only when the evidence says the task is frontier. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=clean single-agent success, o[1]=partial progress/small-team gain, o[2]=repeated failure; columns s[0]=routine, s[1]=near-frontier, s[2]=frontier
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=single agent, u[1]=small swarm, u[2]=large swarm
C[3,type=float]         # Log-preference over o: o[0] best, o[1] next, o[2] worst
D[3,1,type=float]       # Prior over s[0]=routine, s[1]=near-frontier, s[2]=frontier
E[3,type=float]         # Habit prior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm
s[3,1,type=float]       # Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure
u[1,type=int]           # Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: noisy progress readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.84, 0.12, 0.04),
  (0.12, 0.80, 0.08),
  (0.04, 0.08, 0.88)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=single agent: sustains routine work and leaves near-frontier/frontier work in place.
# Slice u[1]=small swarm: pulls near-frontier work back to routine and makes partial progress on frontier work.
# Slice u[2]=large swarm: converts frontier work toward near-frontier/routine but adds churn on routine work.
B={
  ( (0.80, 0.08, 0.03),
    (0.16, 0.68, 0.27),
    (0.04, 0.24, 0.70) ),
  ( (0.52, 0.85, 0.10),
    (0.38, 0.12, 0.48),
    (0.10, 0.03, 0.42) ),
  ( (0.32, 0.60, 0.32),
    (0.44, 0.30, 0.56),
    (0.24, 0.10, 0.12) )
}

# C: log-preferences; efficient resolution ranks o[0] clean success > o[1] partial progress > o[2] repeated failure.
C={(1.6, 0.2, -1.4)}

# D: prior over the task position at the first decision; routine work is the largest single
# share, but the near-frontier and frontier mass leaves the allocation genuinely uncertain.
D={(0.45, 0.35, 0.20)}

# E: near-uniform habit prior over allocations, with no strong preference for swarm size.
E={(0.34, 0.34, 0.32)}

## Equations

# Generative model for the frontier-task allocator:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=routine, s[1]=near-frontier, s[2]=frontier to o[0]=clean success, o[1]=partial progress, o[2]=repeated failure.
# B[u, s', s] = P(s' | s, u) encodes allocation outcomes for u[0]=single agent, u[1]=small swarm, u[2]=large swarm.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: an allocation is preferred when it is likely to produce clean single-agent success (o[0]).
# Epistemic work: an allocation is preferred when its outcome most sharply separates routine, near-frontier, and frontier work.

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

## Footer

Frontier-Task Swarm Allocator v2 - Active Inference refinement of a16z Big Ideas 2027 idea M13 (Andrew Tretyakov: "A swarm will be useful only at the frontier").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
