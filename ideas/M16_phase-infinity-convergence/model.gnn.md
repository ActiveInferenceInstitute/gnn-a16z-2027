# GNN Model: Phase-Infinity Evidence Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

This is a compact categorical Active Inference model of the science-services convergence in "Phase ∞: The science + services convergence": the decision maker is a healthcare product or services company leader choosing whether to keep a siloed handoff, mine real-world data, or productize the Phase ∞ bridge between science and services. The hidden state s is the stage of the evidence loop: s[0] a siloed handoff with no visibility into real-world performance, s[1] real-world signal captured from continuous health data and direct-to-patient channels, and s[2] a perpetual evidence-generation machine with research participation built into everyday care. Observations o are noisy evidence readouts: o[0] blind handoff, o[1] real-world signal, and o[2] validated real-world evidence. Actions u are u[0] keep the siloed handoff, u[1] mine real-world data, and u[2] build the Phase ∞ bridge; C prefers validated evidence over real-world signal over blind handoffs, and D starts mostly at the siloed handoff described as today's default. B is state-contingent: mining moves s[0] to s[1] and keeps a running s[2] loop fed with fresh signal, building the bridge converts s[1] strongly to s[2] but yields little validated evidence from a siloed start and decays s[2] without fresh data, and keeping the siloed handoff erodes visibility and is a deliberately dominated status-quo foil. Because real-world performance is never directly observed, the leader must infer evidence quality from the stream and change the operating posture as the belief changes. The intended adaptive policy mines data while siloed, builds the bridge once signal is captured, then keeps mining fresh data to sustain validation; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=blind handoff, o[1]=real-world signal, o[2]=validated evidence; columns s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=keep siloed (dominated foil), u[1]=mine real-world data, u[2]=build Phase ∞ bridge
C[3,type=float]         # Log-preference over o: o[2]=validated evidence best, o[1]=real-world signal next, o[0]=blind handoff worst
D[3,1,type=float]       # Prior over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence
E[3,type=float]         # Habit prior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge
s[3,1,type=float]       # Current hidden-state belief: s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence
o[3,1,type=int]         # Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence
u[1,type=int]           # Chosen action index: u[0]=keep siloed, u[1]=mine data, u[2]=build bridge
π[3,type=float]         # Policy posterior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge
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

# A: noisy evidence readout P(o | s); rows are o[0]=blind handoff, o[1]=real-world signal, o[2]=validated evidence;
# columns are s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence; every column sums to 1.
A={
  (0.90, 0.10, 0.03),
  (0.07, 0.78, 0.12),
  (0.03, 0.12, 0.85)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=keep siloed handoff (deliberately dominated status-quo foil): preserves s0 (next s0=0.86),
# erodes s1 toward s0 (0.52) and s2 toward s0 (0.58).
# Slice u[1]=mine real-world data: moves s0 toward s1 (next s1=0.66), sustains s1 (0.68), and keeps
# perpetual-evidence s2 fed with fresh signal (next s2=0.62).
# Slice u[2]=build the Phase ∞ bridge: weak from siloed s0 (next s0=0.68); converts s1 strongly to
# s2 (0.79); decays s2 without new data (next s2=0.22, s1=0.50).
B={
  ( (0.86, 0.52, 0.58),
    (0.12, 0.40, 0.30),
    (0.02, 0.08, 0.12) ),
  ( (0.26, 0.12, 0.04),
    (0.66, 0.68, 0.34),
    (0.08, 0.20, 0.62) ),
  ( (0.68, 0.05, 0.28),
    (0.24, 0.16, 0.50),
    (0.08, 0.79, 0.22) )
}

# C: log-preferences over o; validated real-world evidence ranks highest, real-world signal next, blind handoff lowest.
C={(-1.65, 0.35, 1.75)}

# D: prior over evidence-loop stages; the siloed handoff dominates as today's default with signal and perpetual evidence still plausible.
D={(0.55, 0.29, 0.16)}

# E: habit prior leans toward the familiar siloed product handoff.
E={(0.44, 0.31, 0.25)}

## Equations

# Generative model for the Phase ∞ evidence loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence to
# o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence.
# B[u, s', s] = P(s' | s, u) for u[0]=keep siloed, u[1]=mine real-world data, u[2]=build the bridge.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -1.65 q(o0 | u) + 0.35 q(o1 | u) + 1.75 q(o2 | u), with C = (-1.65, 0.35, 1.75).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.44, 0.31, 0.25) and gamma = 16.
# Pragmatic work: mining u1 is the entry action at D (EU 0.234, policy mass 0.943) and sustains s2;
# building the bridge u2 converts s1 to s2; keeping siloed u0 is a deliberately dominated foil with
# EFE-optimal points 0/231 on the belief grid and is never selected.
# Epistemic work: building the bridge u2 is IG-maximal over most of the simplex (210/231 grid points;
# mean IG 0.531 vs 0.427 for u1 and 0.415 for u0). Mining u1 is never IG-maximal (0/231) and is chosen
# for pragmatic pathway value, not for information gain; u0 is IG-maximal in 21 mid-loop points but
# remains pragmatically dominated.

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

Phase-Infinity Evidence Loop v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M16 (Julie Yoo: "Phase ∞: The science + services convergence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
