# GNN Model: Engineered Serendipity Broker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A compact categorical Active Inference model of the engineered-serendipity thesis in "The agentic watercooler engineers serendipity", in which the decision maker is an agentic serendipity broker, a routing layer or shared-space platform, deciding how to expose an agent's request to information and other agents. Hidden state s tracks the agent's information environment: s[0] is a narrow retrieval loop, s[1] is loose shared-space exposure, and s[2] is a fruitful unexpected connection. Observations o are noisy readouts of what routing surfaces: o[0] is an exact echo only, o[1] is an adjacent half-relevant signal, and o[2] is an unexpected fruitful connection. Actions u are u[0] direct precision retrieval, u[1] fuzzy adjacent search, and u[2] release into a shared watercooler space. C prefers fruitful serendipity (o[2] > o[1] > o[0]); D starts heavily on the narrow retrieval loop because most agents today are built for precision and retrieve exactly what they were asked for. Because the broker never directly observes whether a candidate match will be fruitful, it must infer the current information environment and route accordingly: use fuzzy search while trapped in the narrow loop, then release the result into the shared space once loose exposure is established, while precision retrieval remains the habit that keeps the loop narrow. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=exact echo, o[1]=adjacent signal, o[2]=fruitful connection
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=narrow retrieval loop, s[1]=loose shared-space exposure, s[2]=fruitful unexpected connection
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection
u[1,type=int]           # u[0]=direct precision retrieval, u[1]=fuzzy adjacent search, u[2]=release into watercooler space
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

# A: noisy readout of what the agent's information environment surfaces; columns are P(o | s) and sum to 1.
# o[0]=exact echo only, o[1]=adjacent half-relevant signal, o[2]=unexpected fruitful connection.
A={
  (0.80, 0.14, 0.04),
  (0.15, 0.68, 0.14),
  (0.05, 0.18, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = direct precision retrieval, u[1] = fuzzy adjacent search,
# u[2] = release into watercooler space.
B={
  ( (0.85, 0.45, 0.35),
    (0.12, 0.40, 0.40),
    (0.03, 0.15, 0.25) ),
  ( (0.15, 0.08, 0.40),
    (0.72, 0.50, 0.35),
    (0.13, 0.42, 0.25) ),
  ( (0.30, 0.05, 0.35),
    (0.55, 0.25, 0.18),
    (0.15, 0.70, 0.47) )
}

# C: log preferences that favor fruitful serendipity: o[0] < o[1] < o[2].
C={(-2.1, 0.3, 2.6)}

# D: start heavily on the narrow retrieval loop.
D={(0.66, 0.24, 0.10)}

# E: habit prior strongly favors direct precision retrieval.
E={(0.46, 0.30, 0.24)}

## Equations

# Model-specific generative model (M11):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=unexpected fruitful connection.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Precision retrieval traps the agent in the
# narrow loop, fuzzy adjacent search is the route into loose exposure, and
# watercooler release is the strongest route from loose exposure to fruitful
# unexpected connection.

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

Engineered Serendipity Broker v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M11 (Maggie Hsu, Frontier: "The agentic watercooler engineers serendipity").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
