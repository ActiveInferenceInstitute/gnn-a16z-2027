# GNN Model: Anomaly-Replication Paradigm Probe

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Anomaly-Replication Paradigm Probe

## ModelAnnotation

This is a compact categorical Active Inference model of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show": the decision maker is a scientific community lead or research program director deciding how to treat an anomalous observation that current theory cannot explain. Hidden states track epistemic status: s[0] a dismissed fringe anomaly, s[1] an independently replicated result that resists explanation, and s[2] a paradigm-crack anomaly that forces theory revision and draws serious attention. Observations are noisy signals: o[0] a dismissible anomaly, o[1] replication in progress, and o[2] a firm replicated result, where fringe reports can produce noisy positive signals, failed replications can read as dismissible, and even a paradigm crack remains contested and reads as ongoing replication. Actions differ in mechanism: u[0] dismissing as fringe collapses every state toward the dismissed anomaly, u[1] independent replication is the central probe that turns fringe claims into replicated results and further replication reopens contestation at a crack, and u[2] theoretical reconciliation converts a replicated result into a paradigm crack but is speculative from fringe and can normalize or backslide an established crack. C=(-2.8, 0.35, 2.6) ranks firm replicated results above replication in progress above dismissible anomalies, D=(0.70, 0.21, 0.09) starts mostly on dismissed fringe matching the essay's current moment, E=(0.50, 0.33, 0.17) reflects paradigm-protective dismissal bias, and the intended policy replicates while fringe, seeks theory reconciliation at a replicated result, then returns to replication to sustain a contested crack; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast that a paradigm shift will occur in 2027.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result; columns s[0]=dismissed fringe, s[1]=replicated result, s[2]=paradigm crack
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=dismiss as fringe, u[1]=independent replication, u[2]=theoretical reconciliation
C[3,type=float]         # Log-preference over o: o[2]=firm replicated result best, o[1]=replication in progress next, o[0]=dismissible anomaly worst
D[3,1,type=float]       # Prior over s[0]=dismissed fringe, s[1]=independently replicated result, s[2]=paradigm-crack anomaly
E[3,type=float]         # Habit prior over u[0]=dismiss, u[1]=independent replication, u[2]=theoretical reconciliation
s[3,1,type=float]       # Current hidden-state belief: s[0]=dismissed fringe anomaly, s[1]=independently replicated result, s[2]=paradigm-crack anomaly
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=dismissed fringe, s'[1]=replicated result, s'[2]=paradigm crack
o[3,1,type=int]         # Observation: o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result
u[1,type=int]           # Chosen action index: u[0]=dismiss as fringe, u[1]=independent replication, u[2]=theoretical reconciliation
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

# A: noisy readout of the anomaly's epistemic status. Rows are o[0]=dismissible
# anomaly, o[1]=replication in progress, o[2]=firm replicated result; columns are
# s[0]=dismissed fringe, s[1]=replicated result, s[2]=paradigm crack; every column
# sums to 1. Asymmetric confusions: fringe reports can emit noisy positive signals
# (o1 0.28, o2 0.14 from s0); failed or contested replication attempts read as
# dismissible o0 0.14 from s1, while a replicated result emits firm o2 0.40 and
# ongoing o1 0.46; an established crack remains contested, reading as ongoing
# replication o1 0.32 while firm results o2 0.64 exist and dismissal is rare 0.04.
A={
  (0.58, 0.14, 0.04),
  (0.28, 0.46, 0.32),
  (0.14, 0.40, 0.64)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=dismiss as fringe (paradigm-protective suppression): s0 stays s0 0.86;
#   replicated s1 is dismissed back to s0 0.58 (s1 0.30, s2 0.12); established crack
#   s2 is suppressed toward s0 0.46 (s1 0.34, s2 0.20) although physical results resist.
# Slice u[1]=independent replication: from fringe s0 yields ongoing replication 0.50,
#   firm results 0.16, and failed/non-replicated 0.34; from replicated s1 strengthens
#   into crack 0.46 while staying contested 0.44 (s0 0.10); from crack s2 further
#   replication reopens contestation (s1 0.54, s2 0.30, s0 0.16).
# Slice u[2]=seek theoretical reconciliation: speculative from fringe (s0 0.48,
#   s1 0.34, s2 0.18); from replicated s1 strongly crystallizes a paradigm crack
#   (s2 0.68, s1 0.24, s0 0.08); from crack s2 reconciliation attempts backslide or
#   domesticate the anomaly (s1 0.46, s2 0.32, s0 0.22).
B={
  ( (0.86, 0.58, 0.46),
    (0.10, 0.30, 0.34),
    (0.04, 0.12, 0.20) ),
  ( (0.34, 0.10, 0.16),
    (0.50, 0.44, 0.54),
    (0.16, 0.46, 0.30) ),
  ( (0.48, 0.08, 0.22),
    (0.34, 0.24, 0.46),
    (0.18, 0.68, 0.32) )
}

# C: log-preferences over observations o0 < o1 < o2 (dismissible < replication in progress < firm replicated).
C={(-2.8, 0.35, 2.6)}

# D: prior over initial hidden states; starts mostly dismissed as fringe, matching
# the essay's current moment where candidate clues are dismissed.
D={(0.70, 0.21, 0.09)}

# E: habit prior over actions; favors dismissing anomalies most, then replication,
# then theoretical reconciliation.
E={(0.50, 0.33, 0.17)}

## Equations

# Generative model for the anomaly-replication paradigm probe:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=dismissed fringe, s[1]=independently replicated
# result, s[2]=paradigm crack to o[0]=dismissible anomaly, o[1]=replication in
# progress, o[2]=firm replicated result.
# B[u, s', s] = P(s' | s, u) for u[0]=dismiss as fringe, u[1]=independent
# replication, u[2]=seek theoretical reconciliation.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.8 q(o0 | u) + 0.35 q(o1 | u) + 2.6 q(o2 | u), with C = (-2.8, 0.35, 2.6).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.50, 0.33, 0.17) and gamma = 16.
# Mechanism reading: pragmatic value rewards firm replicated results; epistemic
# value rewards independent replication from fringe s0 and contested mixed beliefs,
# while theory work crystallizes a replicated result s1 into a crack. Dismissal
# collapses toward the least-preferred observation; further replication reopens
# contestation at s2 while theory work from s2 can backslide or domesticate.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M21.json and the manuscript table; no hand-copied
# numerics are asserted here.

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

Anomaly-Replication Paradigm Probe v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M21 (Tom Hollands: "Cracks in the scientific paradigm begin to show").
Redesigned A/B/C/D/E with contested-replication observation confusions and replication/theory transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
