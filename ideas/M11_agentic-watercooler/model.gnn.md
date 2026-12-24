# GNN Model: Engineered Serendipity Broker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A compact categorical Active Inference model of the engineered-serendipity thesis in "The agentic watercooler engineers serendipity", in which the decision maker is an agentic serendipity broker, a routing layer or shared-space platform, deciding how to expose an agent's request to information and other agents. Hidden state s tracks the agent's information environment: a narrow retrieval loop (s0), loose shared-space exposure (s1), or a fruitful unexpected connection (s2). Observations o are noisy readouts of what routing surfaces—an exact echo only (o0), an adjacent half-relevant signal (o1), and an unexpected fruitful connection (o2)—and actions u are direct precision retrieval (u0), fuzzy adjacent search (u1), and release into a shared watercooler space (u2). The preference vector C favors fruitful serendipity (o2 > o1 > o0), and D starts most mass on the narrow retrieval loop. This is a coarse illustrative decision architecture, not an empirical forecast of serendipity rates.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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
A={
  (0.80, 0.14, 0.04),
  (0.15, 0.68, 0.14),
  (0.05, 0.18, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = direct precision retrieval, action 1 = fuzzy adjacent search, action 2 = release into watercooler space.
B={
  ( (0.82, 0.44, 0.30),
    (0.13, 0.42, 0.34),
    (0.05, 0.14, 0.36) ),
  ( (0.22, 0.06, 0.04),
    (0.60, 0.46, 0.22),
    (0.18, 0.48, 0.74) ),
  ( (0.24, 0.05, 0.02),
    (0.54, 0.37, 0.12),
    (0.22, 0.58, 0.86) )
}

# C: log preferences that favor fruitful serendipity: o0 < o1 < o2.
C={(-2.1, 0.4, 2.6)}

# D: start heavily on the narrow retrieval loop.
D={(0.68, 0.22, 0.10)}

# E: habit prior strongly favors direct precision retrieval.
E={(0.50, 0.28, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes precision retrieval narrow the loop, fuzzy search the main path into loose exposure, and watercooler release the strongest route from loose exposure to fruitful unexpected connection.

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

Engineered Serendipity Broker v1 - GNN representation of a16z Big Ideas 2027 idea M11 (Maggie Hsu, Frontier: "The agentic watercooler engineers serendipity").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
