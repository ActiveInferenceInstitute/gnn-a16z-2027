# GNN Model: Bio-Computing Validation Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bio-Computing Validation Gate

## ModelAnnotation

This is a compact categorical Active Inference model of the bio-computing thesis in "We’ll see early commercial applications of bio-computing": the decision maker is a bio-computing platform or venture lead choosing whether to sustain and stabilize cultures, validate in drug discovery, or scale toward a new computing architecture. The hidden state s is the maturity of the neuron-on-chip platform: s[0] a fragile tissue demo whose cultures die and whose microfluidics and bio-manufacturing are immature, s[1] a viable large-scale assay above 100M neurons that can serve drug discovery and testing, and s[2] a commercial bio-computing architecture with traction and a credible path beyond silicon. Observations o are noisy viability and traction readouts: o[0] viability failure, o[1] a validation signal from useful assays, and o[2] commercial traction; actions u are u[0] sustain and stabilize cultures, u[1] validate in drug discovery and testing, and u[2] scale toward a new architecture. C ranks commercial traction above validation signal above viability failure, and D starts mostly in the fragile tissue-demo state because living things die and commercial traction is only now becoming plausible. B is state-contingent: sustaining cultures matures s[0] into s[1] but cannot hold s[2]; validating is premature from s[0], sustains s[1], and keeps s[2] alive through contracts and revenue; scaling converts s[1] to s[2] but fails from s[0] and erodes s[2] when repeated without maintenance. Because maturity is not directly observed, the platform must infer it from failures, validation signals, and traction and switch investment as the belief shifts. The intended adaptive policy sustains cultures while fragile, scales once a viable assay is evident, then validates to hold commercial traction; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction; columns s[0]=fragile tissue demo, s[1]=viable large-scale assay, s[2]=commercial architecture
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=sustain cultures, u[1]=validate in drug discovery, u[2]=scale toward new architecture
C[3,type=float]         # Log-preference over o: o[2]=commercial traction best, o[1]=validation signal next, o[0]=viability failure worst
D[3,1,type=float]       # Prior over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
E[3,type=float]         # Habit prior over u[0]=sustain cultures, u[1]=validate, u[2]=scale
s[3,1,type=float]       # Current hidden-state belief: s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
o[3,1,type=int]         # Observation: o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction
u[1,type=int]           # Chosen action index: u[0]=sustain cultures, u[1]=validate, u[2]=scale
π[3,type=float]         # Policy posterior over u[0]=sustain cultures, u[1]=validate, u[2]=scale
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

# A: noisy viability and traction readout P(o | s); rows are o[0]=viability failure, o[1]=validation signal,
# o[2]=commercial traction; columns are s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture; columns sum to 1.
A={
  (0.86, 0.08, 0.03),
  (0.11, 0.80, 0.12),
  (0.03, 0.12, 0.85)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=sustain and stabilize cultures: matures fragile s0 toward viable s1 (next s1=0.76),
# holds or slips around viable s1 (s1=0.68), but cannot hold commercial s2 (s2=0.28, s1=0.54).
# Slice u[1]=validate in drug discovery and testing: premature from s0 (next s0=0.74), sustains s1
# (s1=0.64) and keeps commercial s2 alive (s2=0.58, s1=0.34).
# Slice u[2]=scale toward a new architecture: mostly fails from fragile s0 (next s0=0.68); converts s1
# strongly to s2 (s2=0.72); erodes s2 when repeated without maintenance (s2=0.40, s1=0.46).
B={
  ( (0.14, 0.18, 0.18),
    (0.76, 0.68, 0.54),
    (0.10, 0.14, 0.28) ),
  ( (0.74, 0.14, 0.08),
    (0.20, 0.64, 0.34),
    (0.06, 0.22, 0.58) ),
  ( (0.68, 0.06, 0.14),
    (0.24, 0.22, 0.46),
    (0.08, 0.72, 0.40) )
}

# C: log-preferences over o; commercial traction is best, validation signal next, viability failure worst.
C={(-2.1, 0.25, 2.3)}

# D: prior over platform maturity; the fragile tissue-demo state dominates because living things die and
# commercial traction is only now becoming plausible.
D={(0.52, 0.31, 0.17)}

# E: habit prior leans mildly toward sustaining cultures, the operational default for a living platform.
E={(0.38, 0.33, 0.29)}

## Equations

# Generative model for the bio-computing validation gate:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=fragile tissue demo, s[1]=viable assay, s[2]=commercial architecture to
# o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction.
# B[u, s', s] = P(s' | s, u) for u[0]=sustain cultures, u[1]=validate in drug discovery, u[2]=scale.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.1 q(o0 | u) + 0.25 q(o1 | u) + 2.3 q(o2 | u), with C = (-2.1, 0.25, 2.3).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.38, 0.33, 0.29) and gamma = 16.
# Pragmatic work: sustaining s0 is the pragmatic move from a fragile demo (pure s0 EU 0.187 vs -1.088 for
# u1 and -0.935 for u2); scaling is optimal at s1 (EU 1.349); validation sustains s2 (EU 1.083 at
# pure s2). At D, u0 (0.451) and u2 (0.546) are near-tied pragmatically and opening observations resolve it.
# Epistemic work: scaling u2 is IG-maximal over 160/231 grid points (mean IG 0.512); validation u1 is
# IG-maximal at 71 points including pure s1 (IG 0.405 vs 0.383 for u0 and 0.330 for u2); sustaining u0
# is never IG-maximal (0/231) yet remains pragmatically required at fragile s0.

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

Bio-Computing Validation Gate v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M15 (Guy Wuollet: "We’ll see early commercial applications of bio-computing").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
