# GNN Model: Goal-to-Experiment Business Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Goal-to-Experiment Business Loop

## ModelAnnotation

A compact categorical Active Inference model of the goal-to-experiment loop in "Every team operates like engineering", in which the decision maker is an experiment-orchestrating agent (or the business experiment system guiding it) pursuing a measurable business goal such as more qualified leads on the same budget. Hidden state s[0] is off-target and uncalibrated, s[1] is a promising candidate under live test, and s[2] is a validated outcome; observations o[0] are a prediction-reality gap, o[1] are a promising but unconfirmed signal, and o[2] is validated goal progress. Actions u[0] simulate candidates cheaply, u[1] run a small live pilot, and u[2] scale a validated move while recording the decision. The preference vector C = (-2.2, -0.1, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.62, 0.24, 0.14) starts most mass on uncalibrated s[0] with residual uncertainty. Because true progress is not directly observed—only noisy experiment evidence arrives—the agent must infer whether a result reflects validation, a promising signal, or still-uncalibrated simulation. In these illustrative transitions simulation is pragmatically favored from s[0], piloting from s[1], and scaling from s[2], while stochastic drift out of validated s[2] keeps the loop returning to earlier stages rather than locking into scaling forever; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress
D[3,1,type=float]       # Prior over initial hidden states: s[0]=off-target/uncalibrated, s[1]=promising under live test, s[2]=validated outcome
E[3,type=float]         # Habit prior over actions: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move
s[3,1,type=float]       # Current hidden-state belief over s[0]=off-target/uncalibrated, s[1]=promising under live test, s[2]=validated outcome
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=off-target/uncalibrated, s'[1]=promising under live test, s'[2]=validated outcome
o[3,1,type=int]         # Observation: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress
u[1,type=int]           # Chosen action index: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move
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
# o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress.
# Noise is asymmetric: validated outcomes occasionally still emit an unconfirmed signal,
# and uncalibrated work can look promising before a live check.
A={
  (0.76, 0.18, 0.05),
  (0.17, 0.64, 0.21),
  (0.07, 0.18, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome.
# Action 0 = u[0] simulate candidates: strongest s[0]->s[1] search move (0.64 from s[0]),
#   keeps some simulated exploration in s[1] and can narrow a candidate toward s[2] (0.32).
# Action 1 = u[1] small live pilot: weak from s[0] (0.52 stays s[0]), strongest s[1]->s[2]
#   validation move (0.52 from s[1]), and disturbs validated s[2] (0.44 to s[1]).
# Action 2 = u[2] scale validated move: premature from s[0] (0.64 stays s[0]) and s[1]
#   (0.24->s[0], 0.40->s[1], 0.36->s[2]), strongest at maintaining s[2] (0.46) with drift.
B={
  ( (0.24, 0.24, 0.32),
    (0.64, 0.44, 0.38),
    (0.12, 0.32, 0.30) ),
  ( (0.52, 0.12, 0.22),
    (0.40, 0.36, 0.44),
    (0.08, 0.52, 0.34) ),
  ( (0.64, 0.24, 0.18),
    (0.30, 0.40, 0.36),
    (0.06, 0.36, 0.46) )
}

# C: log preferences that favor validated goal progress: o[0] < o[1] < o[2].
C={(-2.2, -0.1, 2.4)}

# D: start mostly off-target with uncalibrated hypotheses, keeping uncertainty over s[1] and s[2].
D={(0.62, 0.24, 0.14)}

# E: habit prior leans toward cheap simulation, with nonzero weight on piloting and scaling.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=prediction-reality gap, o[1]=promising unconfirmed signal,
# o[2]=validated goal progress, and s[0]=off-target/uncalibrated, s[1]=promising under live test,
# s[2]=validated outcome; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) - 0.1 q(o1 | u) + 2.4 q(o2 | u),
#   which rewards actions whose predicted observations move toward o[2]=validated goal progress.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.62, 0.24, 0.14) with E=(0.42, 0.34, 0.24):
#   u0: EU=-0.080, IG=0.261, neg-EFE=+0.182, q(pi=u0)=0.858
#   u1: EU=-0.227, IG=0.308, neg-EFE=+0.081, q(pi=u1)=0.139
#   u2: EU=-0.430, IG=0.302, neg-EFE=-0.127, q(pi=u2)=0.003
# Model-specific reading: at pure s[0] simulation u[0] has the best EU (-0.19 vs -0.67 and -0.88)
# and wins despite slightly lower IG than u[1] (0.22 vs 0.24); at s[1] live pilot u[1] has the
# best EU (+0.66); at s[2] scaling u[2] has the best EU (+0.47). Over the 21x21 belief simplex
# u[2] has the broadest predicted-state spread and is IG-maximal on most grid beliefs (164/231,
# mean IG 0.286/0.302/0.311 for u0/u1/u2), so the epistemic term is a side effect rather than the
# driver of simulation; pragmatic EU drives the early loop and drift out of s[2] forces returns.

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

Goal-to-Experiment Business Loop v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M07 (Seema Amble, Apps: "Every team operates like engineering").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
