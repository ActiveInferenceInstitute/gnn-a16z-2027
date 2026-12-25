# GNN Model: Bio-Computing Validation Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bio-Computing Validation Gate

## ModelAnnotation

A compact categorical Active Inference model of the bio-computing thesis in "We’ll see early commercial applications of bio-computing". The decision maker is a bio-computing platform lead deciding where the next unit of investment goes, and the hidden state s is the maturity of the neuron-on-chip platform: s[0] a fragile tissue demo whose cultures die and whose microfluidics and bio-manufacturing are immature, s[1] a viable large-scale assay above 100M neurons that can serve drug discovery and testing, and s[2] a commercial bio-computing architecture with traction and a credible path beyond silicon. Observations o are noisy viability and traction readouts: o[0] viability failure, o[1] a validation signal from useful assays, and o[2] commercial traction. Actions u are u[0] sustain and stabilize cultures, u[1] validate in drug discovery and testing, and u[2] scale toward a new architecture. C prefers commercial traction (o[2] > o[1] > o[0]), D starts mostly in the fragile demo state because living things die, and B is state-contingent: sustaining cultures matures a fragile demo into a viable assay, scaling converts a viable assay into a commercial architecture but mostly fails from a fragile base, and validation contracts are what keep a commercial architecture alive once it exists. Because maturity is not directly observed, the platform must infer it from failures, validation signals, and traction, and it must switch investment as the belief shifts. The intended adaptive policy sustains cultures while fragile, scales once a viable assay is evident, then validates in drug discovery to sustain commercial traction, with returns to culture work when viability decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction; columns s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=sustain cultures, u[1]=validate, u[2]=scale
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
E[3,type=float]         # Habit prior over u[0]=sustain cultures, u[1]=validate, u[2]=scale
s[3,1,type=float]       # Current hidden-state belief: s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction
u[1,type=int]           # Chosen action index: u[0]=sustain cultures, u[1]=validate, u[2]=scale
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

# A: noisy viability and traction readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.90, 0.07, 0.03),
  (0.07, 0.86, 0.07),
  (0.03, 0.07, 0.90)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=sustain and stabilize cultures: keeps fragile tissue alive long enough to mature into a viable
# assay, but investment in microfluidics alone cannot hold a commercial architecture.
# Slice u[1]=validate in drug discovery and testing: premature from s[0], sustains s[1], and keeps s[2] alive
# with validation contracts and revenue.
# Slice u[2]=scale toward a new architecture: converts s[1] into s[2], mostly fails from a fragile s[0] base,
# and erodes s[2] when repeated without culture maintenance.
B={
  ( (0.20, 0.25, 0.05),
    (0.72, 0.65, 0.40),
    (0.08, 0.10, 0.55) ),
  ( (0.70, 0.10, 0.05),
    (0.25, 0.70, 0.20),
    (0.05, 0.20, 0.75) ),
  ( (0.60, 0.10, 0.10),
    (0.30, 0.30, 0.35),
    (0.10, 0.60, 0.55) )
}

# C: log-preferences; commercial traction ranks o[2] > o[1] validation signal > o[0] viability failure.
C={(-1.6, 0.1, 1.9)}

# D: prior over platform maturity; the fragile tissue-demo state dominates because living things die and
# commercial traction is only now becoming plausible.
D={(0.55, 0.30, 0.15)}

# E: habit prior leans mildly toward sustaining cultures, the operational default for a living platform.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model for the bio-computing validation gate:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture to
# o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction.
# B[u, s', s] = P(s' | s, u) for u[0]=sustain cultures, u[1]=validate in drug discovery, u[2]=scale.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: investment is preferred when it is likely to yield validation signal (o[1]) or
# commercial traction (o[2]) rather than another viability failure (o[0]).
# Epistemic work: an assay or scaling attempt is preferred when its readout most clearly reveals whether
# the culture is fragile, viable, or already commercial, so uncertainty is resolved before capital is committed.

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

Bio-Computing Validation Gate v2 - Active Inference refinement of a16z Big Ideas 2027 idea M15 (Guy Wuollet: "We’ll see early commercial applications of bio-computing").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
