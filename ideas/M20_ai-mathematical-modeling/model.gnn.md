# GNN Model: Model-Formulation Search Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Model-Formulation Search Loop

## ModelAnnotation

A compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling". The decision maker is an applied mathematician or modeling lead choosing among hand-formulating a model from experience (u0), using AI tools to generate alternative formalizations (u1), or stress-testing a candidate against the real-world problem (u2). Hidden state s[0..2] tracks the quality of the current formulation: ill-posed or bloated (s0), a promising candidate (s1), or a balanced model that is both tractable and sharp (s2), and noisy observations o[0..2] read out an intractable or uninformative formulation (o0), partial promise (o1), or a tractable and sharp formulation (o2). The log-preference vector C ranks tractable sharp models above partial promise above intractable bloated ones, and the prior D starts mostly on the ill-posed state because formulation begins with trial and error. The formulation's true quality is not directly observed, so the agent must infer it from tractability and sharpness feedback and decide whether the next iterate should explore or commit. The intended adaptive policy is to generate alternatives when the formulation looks ill-posed, stress-test once a promising candidate emerges, and consolidate with human experience when a balanced model is already in hand. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI's effect on mathematical modeling productivity.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced
o[3,1,type=int]         # Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp
u[1,type=int]           # Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem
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

# A: noisy readout of formulation quality; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.74, 0.17, 0.05),
  (0.21, 0.68, 0.17),
  (0.05, 0.15, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = hand-formulate from experience, action 1 = AI-generate alternatives, action 2 = stress-test against the problem.
# u0 (human experience) is slow from s0 but strongly preserves a balanced model s2.
# u1 (AI alternatives) moves an ill-posed formulation s0 to a promising candidate s1,
#    but churning alternatives can disturb a balanced model.
# u2 (stress-testing) converts a promising candidate s1 into a balanced model s2,
#    but cannot fix an ill-posed formulation on its own.
B={
  ( (0.78, 0.25, 0.05),
    (0.18, 0.60, 0.20),
    (0.04, 0.15, 0.75) ),
  ( (0.12, 0.10, 0.15),
    (0.68, 0.55, 0.45),
    (0.20, 0.35, 0.40) ),
  ( (0.30, 0.05, 0.05),
    (0.55, 0.15, 0.25),
    (0.15, 0.80, 0.70) )
}

# C: log-preferences over observations o0 < o1 < o2 (intractable < partial promise < tractable and sharp).
C={(-2.5, 0.0, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly ill-posed or bloated.
D={(0.55, 0.30, 0.15)}

# E: habit prior over actions; leans toward human hand-formulation from experience.
E={(0.40, 0.35, 0.25)}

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
# The pragmatic term drives toward tractable, sharp formulations (o2); the epistemic
# term rewards iterations that make the next tractability/sharpness feedback diagnostic.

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

Model-Formulation Search Loop v2 - GNN representation of a16z Big Ideas 2027 idea M20 (Tim Roughgarden: "AI-assisted mathematical modeling").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
