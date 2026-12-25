# GNN Model: Phase-Infinity Evidence Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

A compact categorical Active Inference model of the science-services convergence in "Phase ∞: The science + services convergence". The decision maker is a healthcare product or services company leader choosing how to connect product development to real-world care, and the hidden state s is the state of the evidence loop: s[0] a siloed handoff with no visibility into real-world performance, s[1] real-world signal captured from continuous health data and direct-to-patient channels, and s[2] a perpetual evidence-generation machine with research participation built into everyday care. Observations o are noisy evidence readouts: o[0] a blind handoff, o[1] real-world signal, and o[2] validated real-world evidence. Actions u are u[0] keep the siloed handoff, u[1] mine real-world data, and u[2] build the Phase ∞ bridge. C prefers validated evidence (o[2] > o[1] > o[0]), D starts mostly at the siloed handoff described as today's default, and B is state-contingent: staying siloed erodes visibility, mining real-world data moves s[0] to s[1] and keeps a running loop fed with fresh signal, and building the Phase ∞ bridge moves s[1] strongly to s[2] but yields little validated evidence from a siloed start. Because real-world performance is never directly observed, the leader must infer evidence quality from the stream and change the operating posture as the belief shifts. The intended adaptive policy mines data while siloed, builds the bridge once signal is captured, then keeps mining fresh data to sustain validation, while the siloed handoff remains a dominated status quo. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=blind handoff, o[1]=real-world signal, o[2]=validated evidence; columns s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=keep siloed, u[1]=mine real-world data, u[2]=build Phase ∞ bridge
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence
E[3,type=float]         # Habit prior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge
s[3,1,type=float]       # Current hidden-state belief: s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated evidence
u[1,type=int]           # Chosen action index: u[0]=keep siloed, u[1]=mine data, u[2]=build bridge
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

# A: noisy evidence readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.85, 0.12, 0.03),
  (0.11, 0.78, 0.12),
  (0.04, 0.10, 0.85)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=keep siloed handoff: preserves s[0] but erodes visibility from s[1] and s[2].
# Slice u[1]=mine real-world data: moves s[0] to s[1] and keeps s[2] fed with fresh signal.
# Slice u[2]=build the Phase ∞ bridge: moves s[1] strongly to s[2] but yields little validated
# evidence from a siloed s[0] and decays from s[2] without new data.
B={
  ( (0.80, 0.35, 0.20),
    (0.15, 0.55, 0.50),
    (0.05, 0.10, 0.30) ),
  ( (0.30, 0.08, 0.03),
    (0.62, 0.62, 0.27),
    (0.08, 0.30, 0.70) ),
  ( (0.55, 0.10, 0.08),
    (0.35, 0.25, 0.42),
    (0.10, 0.65, 0.50) )
}

# C: log-preferences; validated real-world evidence ranks o[2] > o[1] real-world signal > o[0] blind handoff.
C={(-1.7, 0.3, 1.8)}

# D: prior over evidence-loop stages; the siloed handoff dominates as the current default.
D={(0.55, 0.30, 0.15)}

# E: habit prior leans toward the familiar siloed product handoff.
E={(0.42, 0.33, 0.25)}

## Equations

# Generative model for the Phase ∞ evidence loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence to
# o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence.
# B[u, s', s] = P(s' | s, u) for u[0]=keep siloed, u[1]=mine real-world data, u[2]=build the bridge.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: data mining and bridge-building are preferred when they are likely to produce
# real-world signal (o[1]) or validated evidence (o[2]) rather than another blind handoff (o[0]).
# Epistemic work: mining is preferred when its stream most sharply reveals whether the company has
# signal at all, so costly bridge construction is not attempted on an unvalidated base.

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

Phase-Infinity Evidence Loop v2 - Active Inference refinement of a16z Big Ideas 2027 idea M16 (Julie Yoo: "Phase ∞: The science + services convergence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
