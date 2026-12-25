# GNN Model: Goal-to-Experiment Business Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Goal-to-Experiment Business Loop

## ModelAnnotation

A compact categorical Active Inference model of the goal-to-experiment loop in "Every team operates like engineering", in which the decision maker is an experiment-orchestrating agent (or the business experiment system guiding it) pursuing a measurable business goal such as more qualified leads on the same budget. Hidden state s[0] is off-target and uncalibrated, s[1] is a promising candidate under live test, and s[2] is a validated outcome; observations o[0] are a prediction-reality gap, o[1] is a promising but unconfirmed signal, and o[2] is validated goal progress; actions u[0] simulate candidates cheaply, u[1] run a small live pilot, and u[2] scale a validated move while recording the decision. The preference vector C orders observations o[2] > o[1] > o[0], and the prior D starts mostly in the uncalibrated state s[0] with residual uncertainty over s[1] and s[2]. Because the true progress of an experiment is not directly observed—only noisy evidence arrives—the agent must infer whether a result reflects validation, a promising signal, or still-uncalibrated simulation. The redesigned transitions make action suitability belief-contingent: simulation is favored while uncalibrated, piloting once a candidate is live, and scaling only once validation is credible, while premature scaling or unnecessary simulation disturbs a validated state. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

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

# A: noisy readout of experiment evidence; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress.
A={
  (0.80, 0.14, 0.05),
  (0.14, 0.70, 0.17),
  (0.06, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome.
# Action 0 = u[0] simulate candidates: strong s[0]->s[1] probe, keeps s[1] under test, disturbs s[2].
# Action 1 = u[1] small live pilot: weak from s[0], strong s[1]->s[2] validation, disturbs s[2].
# Action 2 = u[2] scale validated move: premature from s[0]/s[1], strongly maintains s[2].
B={
  ( (0.12, 0.12, 0.10),
    (0.78, 0.70, 0.55),
    (0.10, 0.18, 0.35) ),
  ( (0.55, 0.05, 0.20),
    (0.42, 0.18, 0.55),
    (0.03, 0.77, 0.25) ),
  ( (0.75, 0.35, 0.03),
    (0.20, 0.55, 0.12),
    (0.05, 0.10, 0.85) )
}

# C: log preferences that favor validated goal progress: o[0] < o[1] < o[2].
C={(-2.2, -0.1, 2.2)}

# D: start mostly off-target with uncalibrated hypotheses, while keeping uncertainty over s[1] and s[2].
D={(0.66, 0.22, 0.12)}

# E: habit prior leans toward cheap simulation.
E={(0.46, 0.32, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=prediction-reality gap, o[1]=promising unconfirmed signal,
# o[2]=validated goal progress, and s[0]=off-target/uncalibrated, s[1]=promising under live test,
# s[2]=validated outcome; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards actions whose predicted observations move toward o[2]=validated goal progress.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards probes that distinguish uncalibrated simulation from live validation.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: while belief favors s[0], simulation u[0] has the best EU+IG;
# once belief shifts to s[1], the pilot u[1] becomes preferred; once s[2] is credible,
# scaling u[2] is preferred while u[0]/u[1] disturb the validated state.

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

Goal-to-Experiment Business Loop v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M07 (Seema Amble, Apps: "Every team operates like engineering").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
