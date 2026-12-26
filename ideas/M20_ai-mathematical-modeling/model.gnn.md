# GNN Model: Model-Formulation Search Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Model-Formulation Search Loop

## ModelAnnotation

This is a compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling": the decision maker is an applied mathematician or modeling lead working with AI tools to formulate a model of a real-world problem. Hidden states track formulation quality: s[0] an ill-posed or bloated formulation that keeps second-order detail, s[1] a promising candidate that captures salient features, and s[2] a balanced model that is both tractable and yields sharp prescriptions. Observations are noisy evaluation readouts: o[0] intractable or uninformative, o[1] partial promise, and o[2] tractable and sharp, where toy-case tractability can make a bloated formulation look sharp or promising and a balanced model can still read as partial promise under stress tests. Actions differ in mechanism: u[0] hand-formulating from human experience is slow from an ill-posed start but best at consolidating a balanced model, u[1] AI-generating alternatives churns quickly through many formalizations and disturbs a balanced model, and u[2] stress-testing against the real-world problem converts a promising candidate into a balanced model but can expose over-simplification in a balanced one. C=(-2.3, 0.2, 2.5) ranks tractable and sharp models above partial promise above intractable or uninformative formulations, D=(0.66, 0.22, 0.12) starts mostly ill-posed because formulation begins with trial and error, E=(0.44, 0.37, 0.19) biases habit toward hand-formulation and AI novelty over stress-testing, and the intended policy generates alternatives while ill-posed, stress-tests a promising candidate, and hand-consolidates once balanced; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI's effect on mathematical modeling productivity.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=intractable/uninformative, o[1]=partial promise, o[2]=tractable and sharp; columns s[0]=ill-posed/bloated, s[1]=promising candidate, s[2]=balanced model
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=hand-formulate, u[1]=AI-generate alternatives, u[2]=stress-test
C[3,type=float]         # Log-preference over o: o[2]=tractable and sharp best, o[1]=partial promise next, o[0]=intractable/uninformative worst
D[3,1,type=float]       # Prior over s[0]=ill-posed/bloated, s[1]=promising candidate, s[2]=balanced model
E[3,type=float]         # Habit prior over u[0]=hand-formulate, u[1]=AI-generate alternatives, u[2]=stress-test
s[3,1,type=float]       # Current hidden-state belief: s[0]=ill-posed or bloated, s[1]=promising candidate, s[2]=balanced model
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced
o[3,1,type=int]         # Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp
u[1,type=int]           # Chosen action index: u[0]=hand-formulate, u[1]=AI-generate alternatives, u[2]=stress-test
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

# A: noisy tractability/sharpness readout. Rows are o[0]=intractable or uninformative,
# o[1]=partial promise, o[2]=tractable and sharp; columns are s[0]=ill-posed/bloated,
# s[1]=promising candidate, s[2]=balanced model; every column sums to 1.
# Asymmetric confusions: from s0 a bloated or ill-posed formulation can look
# tractable and sharp on a toy case (0.20) or partially promising (0.28); from s1 a
# promising candidate can read as tractable and sharp (0.30) or intractable (0.24);
# from s2 a balanced model still reads as partial promise under stress tests or
# neglected second-order detail (0.28) and occasionally intractable (0.10).
A={
  (0.52, 0.24, 0.10),
  (0.28, 0.46, 0.28),
  (0.20, 0.30, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=hand-formulate from experience: slow from an ill-posed start (s0 0.68,
#   s1 0.24, s2 0.08), refines a promising candidate (s2 0.44, s1 0.44, s0 0.12),
#   and consolidates a balanced model best (s2 0.76, s1 0.16, s0 0.08).
# Slice u[1]=AI-generate alternatives (high-throughput trial-and-error churn): from
#   s0 produces many variants (s1 0.48, s2 0.22, s0 0.30); from s1 quickly yields
#   balanced candidates (s2 0.42) alongside bloat (s0 0.22) and promising variants
#   (s1 0.36); from s2 churning alternatives disturbs the balanced model (s2 0.40,
#   s1 0.38, s0 0.22).
# Slice u[2]=stress-test against the problem: exposes ill-posedness from s0
#   (s0 0.62, s1 0.28, s2 0.10); converts a promising candidate to balanced s2 0.66
#   (s1 0.26, s0 0.08); can demote a balanced model when stress tests expose
#   oversimplification or misspecified salient features (s2 0.56, s1 0.32, s0 0.12).
B={
  ( (0.68, 0.12, 0.08),
    (0.24, 0.44, 0.16),
    (0.08, 0.44, 0.76) ),
  ( (0.30, 0.22, 0.22),
    (0.48, 0.36, 0.38),
    (0.22, 0.42, 0.40) ),
  ( (0.62, 0.08, 0.12),
    (0.28, 0.26, 0.32),
    (0.10, 0.66, 0.56) )
}

# C: log-preferences over observations o0 < o1 < o2 (intractable < partial promise < tractable and sharp).
C={(-2.3, 0.2, 2.5)}

# D: prior over initial hidden states; starts mostly on an ill-posed or bloated
# formulation with smaller shares on promising and balanced models.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions; leans toward hand-formulation and AI novelty,
# underweighting stress-testing against the real-world problem.
E={(0.44, 0.37, 0.19)}

## Equations

# Generative model for the model-formulation search loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=ill-posed/bloated, s[1]=promising candidate,
# s[2]=balanced model to o[0]=intractable/uninformative, o[1]=partial promise,
# o[2]=tractable and sharp.
# B[u, s', s] = P(s' | s, u) for u[0]=hand-formulate, u[1]=AI-generate alternatives,
# u[2]=stress-test against the real-world problem.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.3 q(o0 | u) + 0.2 q(o1 | u) + 2.5 q(o2 | u), with C = (-2.3, 0.2, 2.5).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.44, 0.37, 0.19) and gamma = 16.
# Mechanism reading: pragmatic value rewards a tractable sharp formulation; epistemic
# value rewards AI generation from ill-posed s0 (broad variants) and stress-testing
# from promising s1 (decisive salience check). AI churning disturbs balanced s2,
# hand-formulation is slow from s0, and stress-testing can demote a balanced model
# when salient features are oversimplified.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M20.json and the manuscript table; no hand-copied
# numerics are asserted here.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10
gamma: 16.0

## Footer

Model-Formulation Search Loop v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M20 (Tim Roughgarden: "AI-assisted mathematical modeling").
Redesigned A/B/C/D/E with toy-case tractability false positives and trial-and-error transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
