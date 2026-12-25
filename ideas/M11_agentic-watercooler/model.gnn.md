# GNN Model: Engineered Serendipity Broker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A compact categorical Active Inference model of the engineered-serendipity thesis in "The agentic watercooler engineers serendipity", in which the decision maker is an agentic serendipity broker—a routing layer or shared-space platform—deciding how to expose an agent's request to information and other agents. Hidden state s[0] is a narrow retrieval loop, s[1] is loose shared-space exposure, and s[2] is a fruitful unexpected connection; observations o[0] are an exact echo only, o[1] is an adjacent half-relevant signal, and o[2] is an unexpected fruitful connection; actions u[0] are direct precision retrieval, u[1] is fuzzy adjacent search, and u[2] is release into a shared watercooler space. The preference vector C favors fruitful serendipity o[2] > o[1] > o[0], and the prior D starts mostly in the narrow retrieval loop matching how most agents are built today. Because the broker cannot directly observe whether a surfaced item is a genuine cross-context match or just an adjacent echo—only noisy readouts of the agent's information environment arrive—it must infer the current exposure state. The redesigned transitions make action suitability belief-contingent: fuzzy adjacent search is favored from the narrow loop, watercooler release is the strongest route from loose exposure into fruitful connection and sustains it, while precision retrieval returns the agent to the narrow loop. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection
D[3,1,type=float]       # Prior over initial hidden states: s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection
E[3,type=float]         # Habit prior over actions: u[0]=direct precision retrieval, u[1]=fuzzy adjacent search, u[2]=release into watercooler space
s[3,1,type=float]       # Current hidden-state belief over s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=narrow retrieval loop, s'[1]=loose shared-space exposure, s'[2]=fruitful unexpected connection
o[3,1,type=int]         # Observation: o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection
u[1,type=int]           # Chosen action index: u[0]=direct precision retrieval, u[1]=fuzzy adjacent search, u[2]=release into watercooler space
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

# A: noisy readout of what the agent's information environment surfaces; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection.
A={
  (0.80, 0.14, 0.04),
  (0.15, 0.68, 0.15),
  (0.05, 0.18, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection.
# Action 0 = u[0] direct precision retrieval: keeps or returns to narrow s[0], collapses exposure and connection.
# Action 1 = u[1] fuzzy adjacent search: strongest s[0]->s[1] move, moderate s[1]->s[2], disturbs s[2].
# Action 2 = u[2] release into watercooler space: weak from narrow s[0], strongest s[1]->s[2] route, maintains s[2].
B={
  ( (0.86, 0.52, 0.30),
    (0.12, 0.43, 0.45),
    (0.02, 0.05, 0.25) ),
  ( (0.60, 0.12, 0.15),
    (0.34, 0.60, 0.50),
    (0.06, 0.28, 0.35) ),
  ( (0.70, 0.06, 0.04),
    (0.25, 0.39, 0.12),
    (0.05, 0.55, 0.84) )
}

# C: log preferences that favor fruitful serendipity: o[0] < o[1] < o[2].
C={(-2.1, 0.2, 2.3)}

# D: start mostly in the narrow retrieval loop while retaining uncertainty over loose exposure and fruition.
D={(0.68, 0.20, 0.12)}

# E: habit prior strongly favors direct precision retrieval.
E={(0.48, 0.28, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=exact echo only, o[1]=adjacent half-relevant signal,
# o[2]=unexpected fruitful connection, and s[0]=narrow retrieval loop, s[1]=loose shared-space exposure,
# s[2]=fruitful unexpected connection; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=direct precision retrieval, u[1]=fuzzy adjacent search, u[2]=release into watercooler space.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards routing whose predicted observations approach o[2]=unexpected fruitful connection.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards exposure that reveals whether the agent is merely adjacent or genuinely connected.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: while belief favors s[0], fuzzy search u[1] beats precision u[0] and
# watercooler release u[2]; once s[1] is credible, release u[2] is strongly preferred; once s[2]
# is credible, u[2] sustains fruitful connection while precision retrieval u[0] collapses it.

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

Engineered Serendipity Broker v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M11 (Maggie Hsu, Frontier: "The agentic watercooler engineers serendipity").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
