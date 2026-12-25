# GNN Model: Anomaly-Replication Paradigm Probe

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Anomaly-Replication Paradigm Probe

## ModelAnnotation

A compact categorical Active Inference model of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show". The decision maker is a scientific community lead or research program director choosing how to treat an anomalous observation: dismiss it as fringe (u0), attempt independent replication (u1), or seek theoretical reconciliation (u2). Hidden state s[0..2] tracks the epistemic status of the anomaly: dismissed fringe anomaly (s0), independently replicated result (s1), or paradigm-crack anomaly that forces theory revision (s2), while noisy observations o[0..2] read out a dismissible anomaly (o0), replication in progress (o1), or a firm replicated result (o2). The log-preference vector C ranks firm replicated results above replication in progress above dismissible anomalies, and the prior D starts mostly on the dismissed-fringe state, matching the essay's claim that the candidate clues are currently dismissed. Because the true status of an anomaly is only partly visible, the agent must infer whether a claim is noise, a replicated result, or a paradigm crack before spending resources on replication or theory. The intended adaptive policy replicates claimed anomalies while they look dismissible, turns to theoretical reconciliation once a result is replicated, and keeps confirming a paradigm crack with replication while returning to reconciliation if the evidence slips. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast that a paradigm shift will occur in 2027.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief: s[0]=dismissed fringe anomaly, s[1]=independently replicated result, s[2]=paradigm-crack anomaly
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=dismissed fringe, s'[1]=replicated result, s'[2]=paradigm crack
o[3,1,type=int]         # Observation: o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result
u[1,type=int]           # Chosen action index: u[0]=dismiss as fringe, u[1]=attempt independent replication, u[2]=seek theoretical reconciliation
π[3,type=float]         # Policy over the three actions (u0, u1, u2)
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

# A: noisy readout of the anomaly's epistemic status; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.78, 0.14, 0.04),
  (0.17, 0.66, 0.20),
  (0.05, 0.20, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = dismiss as fringe, action 1 = attempt independent replication, action 2 = seek theoretical reconciliation.
# u0 (dismissal) keeps fringe claims on the fringe and pushes replicated results back toward dismissal.
# u1 (replication) moves a dismissed fringe claim to a replicated result and best
#    consolidates an already-replicated paradigm crack, but leaves some room to slip.
# u2 (theoretical reconciliation) converts a replicated result into a paradigm crack,
#    but is less effective once the crack is already established.
B={
  ( (0.82, 0.45, 0.25),
    (0.15, 0.45, 0.45),
    (0.03, 0.10, 0.30) ),
  ( (0.15, 0.05, 0.04),
    (0.70, 0.50, 0.30),
    (0.15, 0.45, 0.66) ),
  ( (0.35, 0.05, 0.08),
    (0.55, 0.15, 0.35),
    (0.10, 0.80, 0.57) )
}

# C: log-preferences over observations o0 < o1 < o2 (dismissible < replication in progress < firm replicated).
C={(-2.0, 0.5, 2.0)}

# D: prior over initial hidden states s0/s1/s2; starts mostly dismissed as fringe, matching the essay's current state.
D={(0.65, 0.25, 0.10)}

# E: habit prior over actions; strongly favors dismissing anomalies.
E={(0.50, 0.25, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),
#   with q(s_0) initialized from D.
# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].
# Epistemic value (expected state information gain): IG(u) = I(S'; O)
#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).
# The pragmatic term favors firm replicated results (o2); the epistemic term favors
# replications that make the anomaly's epistemic status informative and reduce dismissive uncertainty.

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
gamma: 16.0

## Footer

Anomaly-Replication Paradigm Probe v2 - GNN representation of a16z Big Ideas 2027 idea M21 (Tom Hollands: "Cracks in the scientific paradigm begin to show").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
