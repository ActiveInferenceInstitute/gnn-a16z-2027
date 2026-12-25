# GNN Model: Goal-to-Experiment Business Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Goal-to-Experiment Business Loop

## ModelAnnotation

A compact categorical Active Inference model of the goal-to-experiment loop in "Every team operates like engineering", in which the decision maker is an experiment-orchestrating agent (or the business experiment system guiding it) pursuing a measurable business goal such as more qualified leads on the same budget. Hidden state s tracks how far the loop has progressed: s[0] is off-target and uncalibrated, s[1] is a promising candidate under live test, and s[2] is a validated outcome. Observations o are noisy readouts of experiment evidence: o[0] is a prediction-reality gap, o[1] is a promising but unconfirmed signal, and o[2] is validated goal progress. Actions u are u[0] simulate candidates cheaply, u[1] run a small live pilot, and u[2] scale the validated move while recording what was tried and why. C prefers validated goal progress (o[2] > o[1] > o[0]), while D places most prior mass on the uncalibrated state because a new goal begins with untested hypotheses and simulations that are not yet trusted. Because the true progress of the loop is only indirectly visible through noisy and possibly uncalibrated evidence, the agent must infer the state and then adapt: simulate while uncalibrated, pay for a live pilot when a candidate is promising, and scale only once validation is credible. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=gap, o[1]=unconfirmed signal, o[2]=validated progress
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=off-target/uncalibrated, s[1]=promising candidate, s[2]=validated outcome
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress
u[1,type=int]           # u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move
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

# A: noisy readout of experiment evidence; columns are P(o | s) and sum to 1.
# o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress.
A={
  (0.80, 0.16, 0.04),
  (0.15, 0.68, 0.16),
  (0.05, 0.16, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = simulate candidates, u[1] = small live pilot, u[2] = scale validated move.
B={
  ( (0.20, 0.25, 0.30),
    (0.70, 0.60, 0.45),
    (0.10, 0.15, 0.25) ),
  ( (0.55, 0.08, 0.15),
    (0.38, 0.27, 0.35),
    (0.07, 0.65, 0.50) ),
  ( (0.70, 0.30, 0.05),
    (0.25, 0.55, 0.20),
    (0.05, 0.15, 0.75) )
}

# C: log preferences that favor validated goal progress: o[0] < o[1] < o[2].
C={(-2.4, -0.2, 2.2)}

# D: start mostly off-target with uncalibrated hypotheses.
D={(0.60, 0.28, 0.12)}

# E: habit prior leans toward cheap simulation.
E={(0.40, 0.34, 0.26)}

## Equations

# Model-specific generative model (M07):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=validated goal progress.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Because B makes simulation the best path out of
# the uncalibrated state, the live pilot the best path to validation, and scaling
# the best move once validated, the policy switches with the inferred state.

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

Goal-to-Experiment Business Loop v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M07 (Seema Amble, Apps: "Every team operates like engineering").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
