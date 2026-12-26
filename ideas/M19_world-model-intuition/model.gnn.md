# GNN Model: Inverse-Question World Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Inverse-Question World Model

## ModelAnnotation

This is a compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer": the decision maker is a scientific research lead deciding how to turn an AI world model's intuition into a grounded discovery. Hidden states track grounding: s[0] an unverified guess, s[1] a checkable candidate with a concrete prediction, and s[2] a verified insight that survived physical-world checking. Observations are noisy model-and-check readouts: o[0] an ungrounded answer, o[1] a testable lead, and o[2] a verified answer, where fluent world-model outputs can masquerade as verified answers or testable leads from s[0] and verified insights continue to generate testable predictions. Actions differ in mechanism: u[0] conventional forward simulation is slow and assumption-locked, u[1] inverse questioning ("What would make this happen?") is a cheap, broad candidate generator that can confabulate and disturb verified insights, and u[2] a fast physical check in a self-driving-lab loop verifies checkable candidates but wastes effort on vague ungrounded guesses and can occasionally produce misleading confirmation. C=(-2.6, 0.3, 2.8) ranks verified answers above testable leads above ungrounded answers, D=(0.60, 0.26, 0.14) starts mostly on unverified guesses, E=(0.50, 0.30, 0.20) reflects conventional-simulation habit, and the intended adaptive policy asks inverse questions while ungrounded, runs a fast physical check once a candidate is testable, and preserves verified insights with forward simulation; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI world-model capability.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer; columns s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check
C[3,type=float]         # Log-preference over o: o[2]=verified answer best, o[1]=testable lead next, o[0]=ungrounded answer worst
D[3,1,type=float]       # Prior over s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight
E[3,type=float]         # Habit prior over u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check
s[3,1,type=float]       # Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight
o[3,1,type=int]         # Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer
u[1,type=int]           # Chosen action index: u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check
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

# A: noisy readout of grounding status. Rows are o[0]=ungrounded answer,
# o[1]=testable lead, o[2]=verified answer; columns are s[0]=unverified guess,
# s[1]=checkable candidate, s[2]=verified insight; every column sums to 1.
# Asymmetric confusions: a fluent world-model answer can read as a testable lead
# (0.34) or even a verified answer (0.24) from s0; a checkable candidate can read
# as ungrounded when a check is ambiguous (0.26), as a testable lead (0.60), or as
# verified (0.14); a verified insight still emits testable leads (0.22) as new
# predictions follow while rarely reading as ungrounded (0.02).
A={
  (0.42, 0.26, 0.02),
  (0.34, 0.60, 0.22),
  (0.24, 0.14, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=forward simulation (assumption-locked and slow): from s0 stays
#   unverified 0.68 with checkable 0.24 and false verified 0.08; from s1 often too
#   coarse or slow to confirm a candidate (s1 0.62, s2 0.24, s0 0.14); from s2
#   preserves verified insight best (s2 0.80, s1 0.14, s0 0.06).
# Slice u[1]=inverse question (high-throughput candidate generator that can
#   confabulate and disturb): from s0 turns guesses into checkable leads 0.66
#   (s0 0.24, s2 0.10); from s1 refines candidates but cannot confirm physically
#   (s1 0.54, s2 0.28, s0 0.18); from s2 chases alternatives and disturbs grounded
#   insight (s2 0.32, s1 0.44, s0 0.24).
# Slice u[2]=fast physical check (self-driving-lab verification): weak on vague
#   unverified guesses (s0 0.70, s1 0.20) with a misleading false-verification risk
#   s2 0.10; converts a checkable candidate to verified insight 0.78 (s1 0.18,
#   s0 0.04); reconfirms verified insight less strongly than simulation (s2 0.56,
#   s1 0.32, s0 0.12).
B={
  ( (0.68, 0.14, 0.06),
    (0.24, 0.62, 0.14),
    (0.08, 0.24, 0.80) ),
  ( (0.24, 0.18, 0.24),
    (0.66, 0.54, 0.44),
    (0.10, 0.28, 0.32) ),
  ( (0.70, 0.04, 0.12),
    (0.20, 0.18, 0.32),
    (0.10, 0.78, 0.56) )
}

# C: log-preferences over observations o0 < o1 < o2 (ungrounded < testable lead < verified answer).
C={(-2.6, 0.3, 2.8)}

# D: prior over initial hidden states; starts mostly on an unverified guess with
# substantial checkable-candidate mass and a small share of verified insights.
D={(0.60, 0.26, 0.14)}

# E: habit prior over actions; favors conventional forward simulation over inverse
# questioning and physical checks.
E={(0.50, 0.30, 0.20)}

## Equations

# Generative model for the inverse-question world model:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=unverified guess, s[1]=checkable candidate,
# s[2]=verified insight to o[0]=ungrounded answer, o[1]=testable lead,
# o[2]=verified answer.
# B[u, s', s] = P(s' | s, u) for u[0]=forward simulation, u[1]=inverse question,
# u[2]=fast physical check.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.6 q(o0 | u) + 0.3 q(o1 | u) + 2.8 q(o2 | u), with C = (-2.6, 0.3, 2.8).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.50, 0.30, 0.20) and gamma = 16.
# Mechanism reading: pragmatic value rewards moving from unverified guess to checked
# insight and preserving verified insight; epistemic value rewards inverse questions
# from s0 (broad candidate generation) and physical checks from s1 (decisive test),
# while forward simulation is assumption-locked from s0 and inverse questioning risks
# disturbing a verified insight at s2.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M19.json and the manuscript table; no hand-copied
# numerics are asserted here.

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
gamma: 16.0

## Footer

Inverse-Question World Model v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M19 (Scott Duke Kominers: "AI will start to see straight to the answer").
Redesigned A/B/C/D/E with domain-specific observation confusions and research-tool transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
