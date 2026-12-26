# GNN Model: Engineered Serendipity Broker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A categorical Active Inference model of Maggie Hsu's engineered serendipity idea, in which the decision maker is an agentic serendipity broker—a routing layer or shared-space platform—deciding how to expose an agent's request to adjacent information and loose agent-to-agent conversation. Hidden state s[0] is a narrow retrieval loop, s[1] is loose shared-space exposure, and s[2] is a fruitful unexpected connection; observations o[0] are exact echo only, o[1] is an adjacent half-relevant signal, and o[2] is an unexpected fruitful connection. Actions u[0] direct precision retrieval (the status-quo precision mode, which here also serves as verification and consolidation once a promising connection exists), u[1] fuzzy adjacent search, and u[2] release into watercooler space; unguided release from a narrow loop mostly returns echoes and noise (u[2] s[0]->s[0] 0.68), so serendipity has to be opened first through adjacent search. Adjacent signals dominate the readout in loose exposure (o[1] 0.68) and still appear more often than a confirmed fruitful connection even in s[2] (o[1] 0.50 vs o[2] 0.44), so serendipity must be inferred across steps rather than read off immediately. The log-preference vector C = (-1.8, 0.3, 2.1) favors fruitful connection over adjacent signal over exact echo, the prior D = (0.66, 0.22, 0.12) starts mostly in the narrow retrieval loop, and the habit prior E = (0.55, 0.27, 0.18) strongly favors precision retrieval; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=exact echo only: retrieval returns only what was directly requested, o[1]=adjacent half-relevant signal: imperfect match or loosely shared note of uncertain usefulness, o[2]=unexpected fruitful connection: cross-context match or conversation produces something new and useful
D[3,1,type=float]       # Prior over initial hidden states: s[0]=narrow retrieval loop confined to precise direct responses, s[1]=loose shared-space exposure to adjacent, half-relevant context, s[2]=fruitful unexpected connection that may lead to a new idea
E[3,type=float]         # Habit prior over actions: u[0]=direct precision retrieval (status-quo foil): exact-request retrieval and verification/consolidation, u[1]=fuzzy adjacent search surfacing imperfectly matched context, u[2]=release into shared watercooler space where information spreads loosely agent to agent
s[3,1,type=float]       # Current hidden-state belief over s[0]=narrow retrieval loop confined to precise direct responses, s[1]=loose shared-space exposure to adjacent, half-relevant context, s[2]=fruitful unexpected connection that may lead to a new idea
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=exact echo only: retrieval returns only what was directly requested, o[1]=adjacent half-relevant signal: imperfect match or loosely shared note of uncertain usefulness, o[2]=unexpected fruitful connection: cross-context match or conversation produces something new and useful
u[1,type=int]           # Chosen action index: u[0]=direct precision retrieval (status-quo foil): exact-request retrieval and verification/consolidation, u[1]=fuzzy adjacent search surfacing imperfectly matched context, u[2]=release into shared watercooler space where information spreads loosely agent to agent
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
# Adjacent signals dominate noisy exposure (o[1] 0.68 in s1) and even a fruitful connection usually
# still reads as adjacent half-relevant context rather than a confirmed match (o[1] 0.50 vs o[2] 0.44
# in s2); exact echoes are common only in the narrow loop (o[0] 0.64 in s0) and rare in s2 (0.06).
A={
  (0.64, 0.14, 0.06),
  (0.30, 0.68, 0.50),
  (0.06, 0.18, 0.44)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection.
# u[0] direct precision retrieval: keeps narrow search narrow from s0 (s0 0.78, s1 0.16, s2 0.06),
#   tends to collapse loose exposure back to precision from s1 (s0 0.46, s1 0.32, s2 0.22), and
#   verifies and consolidates a fruitful connection from s2 (s2 0.66, s1 0.22, s0 0.12).
# u[1] fuzzy adjacent search: opens loose exposure from s0 (s1 0.62, s0 0.26, s2 0.12), sustains
#   loose exposure from s1 (s1 0.58, s2 0.32, s0 0.10), and further searching dilutes a confirmed
#   s2 (s1 0.46, s2 0.40, s0 0.14).
# u[2] release into watercooler space: weak and noisy from narrow s0 (s0 0.68, s1 0.22, s2 0.10),
#   is the strongest loose-exposure-to-fruitful route from s1 (s2 0.58, s1 0.30, s0 0.12), and lets
#   an unmaintained connection fade back toward s1 from s2 (s1 0.48, s2 0.40, s0 0.12).
B={
  ( (0.78, 0.46, 0.12),
    (0.16, 0.32, 0.22),
    (0.06, 0.22, 0.66) ),
  ( (0.26, 0.10, 0.14),
    (0.62, 0.58, 0.46),
    (0.12, 0.32, 0.40) ),
  ( (0.68, 0.12, 0.12),
    (0.22, 0.30, 0.48),
    (0.10, 0.58, 0.40) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-1.80, 0.30, 2.10)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.55, 0.27, 0.18)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=exact echo only: retrieval returns only what was directly requested, o[1]=adjacent half-relevant signal: imperfect match or loosely shared note of uncertain usefulness,
# o[2]=unexpected fruitful connection: cross-context match or conversation produces something new and useful; s[0]=narrow retrieval loop confined to precise direct responses,
# s[1]=loose shared-space exposure to adjacent, half-relevant context, s[2]=fruitful unexpected connection that may lead to a new idea.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=direct precision retrieval (status-quo foil): exact-request retrieval and verification/consolidation,
# u[1]=fuzzy adjacent search surfacing imperfectly matched context, u[2]=release into shared watercooler space where information spreads loosely agent to agent.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -1.80 q(o0 | u) + 0.30 q(o1 | u) + 2.10 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.55, 0.27, 0.18)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: fuzzy search u[1] opens adjacent context from narrow s[0]; watercooler release u[2]
# converts loose exposure s[1] into fruitful connection s[2]; precision retrieval u[0] verifies and
# consolidates the connection at s[2] and avoids diluting it further.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M11.json and the manuscript table.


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

Engineered Serendipity Broker v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M11 (Maggie Hsu, Frontier: "The agentic watercooler engineers serendipity").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
