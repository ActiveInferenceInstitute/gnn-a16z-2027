# GNN Model: Anomaly-Replication Paradigm Probe

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Anomaly-Replication Paradigm Probe

## ModelAnnotation

A compact categorical Active Inference model of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show". The decision maker is a scientific community lead or research program director choosing how to treat an anomalous observation: dismiss it as fringe (u0), attempt independent replication (u1), or seek theoretical reconciliation (u2). Hidden state s[0..2] tracks the anomaly's epistemic status: dismissed fringe anomaly (s0), independently replicated result (s1), or paradigm-crack anomaly that forces theory revision (s2), while noisy observations o[0..2] read out a dismissible anomaly (o0), replication in progress (o1), or a firm replicated result (o2). The vector C=(-2.2, 0.4, 2.2) ranks firm replicated results above replication in progress above dismissible anomalies, and D=(0.64, 0.24, 0.12) starts mostly on the dismissed-fringe state matching the essay's claim that the candidate clues are currently dismissed. Because the status of an anomaly is only partly visible, the agent must infer whether a claim is noise, a replicated result, or a paradigm crack before spending resources on replication or theory work. Independent replication is exercised as the central probe on every seed 0-4 and on the seed-0 rollout (u1=12, u2=8; u0=0 because dismissal is a deliberately dominated illustrative foil on the stated preferences). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast that a paradigm shift will occur in 2027.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=dismissible anomaly, o1=replication in progress, o2=firm replicated result
D[3,1,type=float]       # Prior over initial hidden states: s0=dismissed fringe, s1=independently replicated result, s2=paradigm-crack anomaly
E[3,type=float]         # Habit prior over actions: u0=dismiss, u1=independent replication, u2=theoretical reconciliation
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

# A: noisy readout of the anomaly's epistemic status. Rows are observations o0/o1/o2
# and columns are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with
# 0.78, s1 emits o1 with 0.64, and s2 emits o2 with 0.77, with moderate confusion
# between replication in progress and a firm replicated result (o1/o2 off-diagonals
# of 0.18 in each direction).
A={
  (0.78, 0.18, 0.05),
  (0.15, 0.64, 0.18),
  (0.07, 0.18, 0.77)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (dismiss as fringe) collapses every previous state toward dismissed fringe
#    (columns s0=(0.88,0.09,0.03), s1=(0.60,0.30,0.10), s2=(0.50,0.33,0.17)); this is
#    a deliberately dominated status-quo foil on the stated C.
# u1 (attempt independent replication) spreads the outcome across fringe, replicated,
#    and crack states (columns s0=(0.34,0.36,0.30), s1=(0.24,0.40,0.36),
#    s2=(0.14,0.56,0.30)), so replication is both a probe and a route to firm results;
#    on an established crack it often reopens the replicated-result state s1.
# u2 (seek theoretical reconciliation) is weak on dismissed fringe (column s0 is
#    (0.42,0.42,0.16)), converts a replicated result into a paradigm crack with
#    probability 0.76, and on an established crack mostly falls back to fringe or
#    replicated states (column s2 is (0.36,0.48,0.16)) because the anomaly resists
#    existing theory.
B={
  ( (0.88, 0.60, 0.50),
    (0.09, 0.30, 0.33),
    (0.03, 0.10, 0.17) ),
  ( (0.34, 0.24, 0.14),
    (0.36, 0.40, 0.56),
    (0.30, 0.36, 0.30) ),
  ( (0.42, 0.06, 0.36),
    (0.42, 0.18, 0.48),
    (0.16, 0.76, 0.16) )
}

# C: log-preferences over observations o0 < o1 < o2 (dismissible < replication in progress < firm replicated).
C={(-2.2, 0.4, 2.2)}

# D: prior over initial hidden states s0/s1/s2; starts mostly dismissed as fringe,
# matching the essay's current state.
D={(0.64, 0.24, 0.12)}

# E: habit prior over actions; favors dismissing anomalies most, then replication,
# then theoretical reconciliation.
E={(0.44, 0.32, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.44, 0.32, 0.24); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.64, 0.24, 0.12):
#   u0: EU = -1.004, IG = 0.194, neg-EFE = -0.810, q(pi = u0) = 0.000
#   u1: EU = +0.183, IG = 0.341, neg-EFE = +0.524, q(pi = u1) = 0.800
#   u2: EU = +0.108, IG = 0.347, neg-EFE = +0.455, q(pi = u2) = 0.200
# Pure-state policy: s0 -> u1 (p = 0.998); s1 -> u2 (p = 1.000); s2 -> u1 (p = 1.000).
# Epistemic reading: u1 is IG-maximal at pure s0 (0.349) and pure s1 (0.333); its
# mean IG over the 21x21 simplex grid is 0.322, essentially tied with u2 (0.324)
# and clearly above dominated u0 (0.248). u1 wins IG on 86/231 grid beliefs, u2 on
# 140, and u0 on 5. At pure s2 the IG-maximal action is actually u0 (0.315), but u0
# is pragmatically dominated; u1 is chosen at s2 on expected utility (0.430 vs
# -0.153 for u2) plus strong IG, not because it is the s2 IG maximum.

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

Anomaly-Replication Paradigm Probe v3 - GNN representation of a16z Big Ideas 2027 idea M21 (Tom Hollands: "Cracks in the scientific paradigm begin to show").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
