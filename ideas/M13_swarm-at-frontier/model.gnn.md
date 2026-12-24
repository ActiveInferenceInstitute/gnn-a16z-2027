# GNN Model: Frontier-Task Swarm Allocator

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Frontier-Task Swarm Allocator

## ModelAnnotation

A compact categorical Active Inference model of the frontier-swarm thesis in "A swarm will be useful only at the frontier". The decision maker is an engineering lead or orchestrator deciding how many agents to assign to a task. Hidden state s tracks the task's position relative to the current model frontier: routine and single-agent solvable (s0), near-frontier where a small coordinated team helps (s1), or frontier work beyond single-agent reach (s2). Observations o are noisy readouts of task difficulty and progress: clean single-agent success (o0), partial progress or small-team gain (o1), and repeated single-agent failure (o2). Actions u are assign a single agent (u0), assign a small coordinated swarm (u1), and assign a large coordinated swarm (u2). The preference vector C favors efficient task resolution with o0 preferred to o1 preferred to o2, and D starts most mass on routine and near-frontier tasks. The model is an illustrative decision architecture, not an empirical forecast of agent performance or swarm economics.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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

# A: noisy readout of task position relative to the model frontier; columns are P(o | s) and sum to 1.
A={
  (0.86, 0.18, 0.04),
  (0.10, 0.68, 0.16),
  (0.04, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = single agent, action 1 = small coordinated swarm, action 2 = large coordinated swarm.
B={
  ( (0.88, 0.22, 0.03),
    (0.09, 0.66, 0.17),
    (0.03, 0.12, 0.80) ),
  ( (0.82, 0.58, 0.10),
    (0.13, 0.34, 0.42),
    (0.05, 0.08, 0.48) ),
  ( (0.76, 0.52, 0.28),
    (0.16, 0.36, 0.46),
    (0.08, 0.12, 0.26) )
}

# C: log preferences that favor efficient task resolution: o2 < o1 < o0.
C={(2.1, 0.3, -1.7)}

# D: most tasks today sit in routine or near-frontier territory.
D={(0.55, 0.30, 0.15)}

# E: mild habit tilt toward larger swarms, reflecting their growing size and ambition.
E={(0.28, 0.36, 0.36)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# Here B encodes how the chosen allocation size (single agent, small swarm, large swarm)
# moves a task between routine, near-frontier, and frontier progress states.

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

Frontier-Task Swarm Allocator v1 - GNN representation of a16z Big Ideas 2027 idea M13 (Andrew Tretyakov: "A swarm will be useful only at the frontier").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
