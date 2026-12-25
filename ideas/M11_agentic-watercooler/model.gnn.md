# GNN Model: Engineered Serendipity Broker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A compact categorical Active Inference model of the engineered-serendipity thesis in "The agentic watercooler engineers serendipity", in which the decision maker is an agentic serendipity broker—a routing layer or shared-space platform—deciding how to expose an agent's request to information and other agents. Hidden state s[0] is a narrow retrieval loop, s[1] is loose shared-space exposure, and s[2] is a fruitful unexpected connection; observations o[0] are an exact echo only, o[1] is an adjacent half-relevant signal, and o[2] is an unexpected fruitful connection. Actions u[0] are direct precision retrieval, retained here as the essay's status-quo foil, u[1] is fuzzy adjacent search, and u[2] is release into a shared watercooler space. The preference vector C = (-2.1, 0.2, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.62, 0.23, 0.15) starts mostly in the narrow retrieval loop matching how most agents are built today. Because the broker cannot directly observe whether a surfaced item is a genuine cross-context match or just an adjacent echo—only noisy readouts of the agent's information environment arrive—it must infer the current exposure state. In these illustrative transitions fuzzy search is pragmatically favored from narrow s[0] and from a fruitful connection s[2], watercooler release is favored from loose exposure s[1], and precision-only retrieval u[0] is deliberately dominated; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection
D[3,1,type=float]       # Prior over initial hidden states: s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection
E[3,type=float]         # Habit prior over actions: u[0]=direct precision retrieval (status-quo foil), u[1]=fuzzy adjacent search, u[2]=release into watercooler space
s[3,1,type=float]       # Current hidden-state belief over s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=narrow retrieval loop, s'[1]=loose shared-space exposure, s'[2]=fruitful unexpected connection
o[3,1,type=int]         # Observation: o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection
u[1,type=int]           # Chosen action index: u[0]=direct precision retrieval (status-quo foil), u[1]=fuzzy adjacent search, u[2]=release into watercooler space
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection.
# Adjacent signals are noisy and overlap with both narrow echoes and genuine fruitful
# matches, while exact echoes are comparatively easy to recognize.
A={
  (0.84, 0.17, 0.05),
  (0.12, 0.64, 0.17),
  (0.04, 0.19, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection.
# Action 0 = u[0] direct precision retrieval (status-quo foil): keeps s[0] narrow (0.82 from s[0]),
#   collapses loose exposure back toward precision (0.44 to s[0]), and erodes fruitful connection.
# Action 1 = u[1] fuzzy adjacent search: best s[0]->s[1] exposure move (0.64 from s[0]),
#   helps loosely exposed agents toward s[2] (0.38), and sustains searching around s[2] (0.42).
# Action 2 = u[2] release into watercooler space: weak from narrow s[0] (0.58 stays s[0]),
#   strongest s[1]->s[2] route (0.56 from s[1]), and lets connections fade back to s[0]/s[1].
B={
  ( (0.82, 0.44, 0.34),
    (0.13, 0.44, 0.42),
    (0.05, 0.12, 0.24) ),
  ( (0.24, 0.20, 0.14),
    (0.64, 0.42, 0.44),
    (0.12, 0.38, 0.42) ),
  ( (0.58, 0.08, 0.22),
    (0.32, 0.36, 0.38),
    (0.10, 0.56, 0.40) )
}

# C: log preferences that favor fruitful serendipity: o[0] < o[1] < o[2].
C={(-2.1, 0.2, 2.4)}

# D: start mostly in the narrow retrieval loop while retaining uncertainty over loose exposure and fruition.
D={(0.62, 0.23, 0.15)}

# E: habit prior leans toward precision retrieval, with meaningful weight on fuzzy search and release.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=exact echo only, o[1]=adjacent half-relevant signal,
# o[2]=unexpected fruitful connection, and s[0]=narrow retrieval loop, s[1]=loose shared-space exposure,
# s[2]=fruitful unexpected connection; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=direct precision retrieval (status-quo foil), u[1]=fuzzy adjacent search,
# u[2]=release into watercooler space.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0 | u) + 0.2 q(o1 | u) + 2.4 q(o2 | u),
#   which rewards routing whose predicted observations approach o[2]=unexpected fruitful connection.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.62, 0.23, 0.15) with E=(0.42, 0.34, 0.24):
#   u0: EU=-0.860, IG=0.303, neg-EFE=-0.557, q(pi=u0)=0.000
#   u1: EU=+0.177, IG=0.317, neg-EFE=+0.495, q(pi=u1)=0.986
#   u2: EU=-0.147, IG=0.399, neg-EFE=+0.251, q(pi=u2)=0.014
# Model-specific reading: precision retrieval u[0] is an illustrative dominated status-quo foil:
# it is never optimal on the 21x21 belief simplex (0/231 grid beliefs). From narrow s[0], fuzzy
# search u[1] has the best EU (-0.03 vs -0.70 for u[2] and -1.23 for u[0]); from loose exposure s[1],
# watercooler release u[2] has the best EU (+0.96 vs +0.45 for u[1]); from a fruitful connection s[2],
# fuzzy search u[1] has the best EU (+0.63 vs +0.44 for u[2]) as the broker searches around the new match.
# Watercooler release u[2] has the widest predicted-state spread and is IG-maximal on most grid
# beliefs (169/231, mean IG 0.338/0.329/0.375 for u0/u1/u2), while fuzzy search u[1] has the lowest
# mean IG; its selection is pragmatic, not information-maximizing.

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

Engineered Serendipity Broker v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M11 (Maggie Hsu, Frontier: "The agentic watercooler engineers serendipity").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
