# GNN Model: Anomaly-Replication Paradigm Probe

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Anomaly-Replication Paradigm Probe

## ModelAnnotation

A compact categorical Active Inference model of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show". The decision maker is a scientific community lead or research program director who can dismiss an anomalous claim as fringe (u0), attempt independent replication (u1), or seek theoretical reconciliation (u2). Hidden state s tracks the epistemic status of the anomaly: dismissed fringe anomaly (s0), independently replicated result (s1), or paradigm-crack anomaly that forces theory revision (s2). Observations o are noisy readouts of the evidence: dismissible anomaly (o0), replication in progress (o1), and firm replicated result (o2). The preference vector C favors firm replicated anomalies over replication in progress over dismissible anomalies, and D starts mostly on the dismissed-fringe state because the essay's clues are currently treated as fringe. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the anomaly's epistemic status; columns are P(o | s) and sum to 1.
A={
  (0.78, 0.12, 0.04),
  (0.17, 0.68, 0.18),
  (0.05, 0.20, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = dismiss as fringe, action 1 = independent replication, action 2 = theoretical reconciliation.
B={
  ( (0.85, 0.55, 0.30),
    (0.12, 0.35, 0.35),
    (0.03, 0.10, 0.35) ),
  ( (0.20, 0.05, 0.03),
    (0.60, 0.35, 0.12),
    (0.20, 0.60, 0.85) ),
  ( (0.45, 0.10, 0.05),
    (0.35, 0.45, 0.15),
    (0.20, 0.45, 0.80) )
}

# C: log preferences that favor firm replicated anomalies: o0 < o1 < o2.
C={(-2.0, 0.5, 2.0)}

# D: start mostly dismissed as fringe, matching the essay's current state.
D={(0.65, 0.25, 0.10)}

# E: habit strongly favors dismissing anomalies.
E={(0.50, 0.25, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that independent replication moves fringe claims toward firm replicated results and paradigm cracks, while dismissal pushes them back toward the fringe.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=20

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
num_timesteps: 20

## Footer

Anomaly-Replication Paradigm Probe v1 - GNN representation of a16z Big Ideas 2027 idea M21 (Tom Hollands: "Cracks in the scientific paradigm begin to show").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
