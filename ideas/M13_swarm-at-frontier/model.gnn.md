# GNN Model: Frontier-Task Swarm Allocator

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

This is a compact categorical Active Inference model of the frontier-swarm thesis in "A swarm will be useful only at the frontier". The decision maker is an engineering lead or orchestrator choosing how many agents to assign to a task in hand, and the hidden state s is the task's residual position on the capability frontier: s[0] routine work a single agent can resolve cleanly, s[1] near-frontier work where a small coordinated team helps, and s[2] frontier work (formal proofs, open research problems) that needs a large coordinated swarm. Observations o are noisy progress readouts: o[0] clean single-agent success, o[1] partial progress or small-team gain, and o[2] repeated single-agent failure. Actions u are u[0] assign a single agent, u[1] assign a small coordinated swarm, and u[2] assign a large coordinated swarm; C prefers clean resolution over partial progress over repeated failure, and the prior D places largest weight on the frontier because the allocator is called when a swarm deployment is being considered while still leaving routine and near-frontier work uncertain. B encodes right-sizing with over-provisioning churn: a single agent sustains routine work but stalls near-frontier and frontier work, a small swarm cracks near-frontier work and makes partial progress on the frontier, and a large swarm cracks frontier work but churns routine and near-frontier work. Because the task's position is never observed directly, the orchestrator must infer it from progress signals and resize the allocation as belief changes. The intended adaptive policy uses a small swarm at broad prior uncertainty, a single agent when clean routine progress is inferred, and a large swarm when repeated failure marks frontier work; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=clean single-agent success, o[1]=partial progress/small-team gain, o[2]=repeated single-agent failure; columns s[0]=routine, s[1]=near-frontier, s[2]=frontier
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=single agent, u[1]=small coordinated swarm, u[2]=large coordinated swarm
C[3,type=float]         # Log-preference over o: o[0]=clean success best, o[1]=partial progress next, o[2]=repeated failure worst
D[3,1,type=float]       # Prior over s[0]=routine, s[1]=near-frontier, s[2]=frontier
E[3,type=float]         # Habit prior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm
s[3,1,type=float]       # Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=routine, s[1]=near-frontier, s[2]=frontier
o[3,1,type=int]         # Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure
u[1,type=int]           # Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm
π[3,type=float]         # Policy posterior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm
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

# A: noisy progress readout P(o | s); rows are o[0]=clean success, o[1]=partial progress, o[2]=repeated failure;
# columns are s[0]=routine, s[1]=near-frontier, s[2]=frontier; every column sums to 1.
A={
  (0.94, 0.05, 0.02),
  (0.04, 0.90, 0.05),
  (0.02, 0.05, 0.93)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=single agent: from s0 clears routine work and keeps it routine (next s0=0.67, s1=0.32, s2=0.01);
# from s1 stalls mostly at s1 (0.86); from s2 leaves frontier work at s2 (0.92).
# Slice u[1]=small coordinated swarm: from s0 adds coordination churn (next s1=0.62); from s1 cracks
# near-frontier work toward s0 (0.66); from s2 makes partial progress to s1 (0.84).
# Slice u[2]=large coordinated swarm: from s0/s1 over-provisions and churns (mostly s1/s2); from s2
# cracks frontier work toward s0 (0.88) with some partial progress to s1 (0.11).
B={
  ( (0.67, 0.12, 0.02),
    (0.32, 0.86, 0.06),
    (0.01, 0.02, 0.92) ),
  ( (0.30, 0.66, 0.04),
    (0.62, 0.18, 0.84),
    (0.08, 0.16, 0.12) ),
  ( (0.03, 0.10, 0.88),
    (0.37, 0.50, 0.11),
    (0.60, 0.40, 0.01) )
}

# C: log-preferences over o; clean success is best, partial progress is middling, repeated failure is worst.
C={(1.9, 0.85, -1.55)}

# D: prior over the task's frontier position; frontier holds the largest single share (0.37) because
# the allocator is invoked when a swarm deployment is under consideration, while routine (0.32) and
# near-frontier (0.31) mass keep the position genuinely uncertain.
D={(0.32, 0.31, 0.37)}

# E: near-uniform habit prior over all three swarm sizes, with a slight tilt toward single/small allocations.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model for the frontier-task swarm allocator:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=routine, s[1]=near-frontier, s[2]=frontier to
# o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated single-agent failure.
# B[u, s', s] = P(s' | s, u) encodes allocation outcomes for u[0]=single agent, u[1]=small swarm,
# u[2]=large swarm, with columns as previous states and rows as next states.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = 1.9 q(o0 | u) + 0.85 q(o1 | u) - 1.55 q(o2 | u), with C = (1.9, 0.85, -1.55).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.36, 0.34, 0.30) and gamma = 16.
# Pragmatic work: expected utility matches allocation size to the inferred task position; at the broad
# prior D it is u1 (EU 0.844 vs u2 0.466 and u0 0.293) that carries policy mass 0.98.
# Epistemic work: on the 21x21 belief grid the large swarm u2 is IG-maximal at 192/231 points
# (mean IG 0.695 vs 0.628 for u0 and 0.612 for u1), because its outcomes spread across all three
# progress readouts; u1 is IG-maximal only near pure corners (37 grid points; 0.579 at pure s0),
# so u1's broad-prior selection is pragmatic, not informational.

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

Frontier-Task Swarm Allocator v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M13 (Andrew Tretyakov: "A swarm will be useful only at the frontier").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
