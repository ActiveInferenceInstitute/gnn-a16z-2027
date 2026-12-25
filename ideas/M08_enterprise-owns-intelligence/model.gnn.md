# GNN Model: Sovereign Enterprise Reward Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Sovereign Enterprise Reward Model

## ModelAnnotation

A compact categorical Active Inference model of the enterprise-ownership thesis in "In 2027, enterprises will take back ownership of their intelligence", in which the decision maker is an enterprise AI lead working with a vertical AI partner to turn proprietary data and employee judgment into sovereign specialized intelligence. Hidden state s[0] is generic and moat-exposed, s[1] is proprietary data and rubrics AI-ready with a reward model in calibration, and s[2] is sovereign specialized intelligence; observations o[0] are a data and rubric gap, o[1] are specialization gains emerging, and o[2] is defensible performance. Actions u[0] make proprietary data and rubrics AI-ready, u[1] train the proprietary reward model, and u[2] deploy and refine the model in production. The preference vector C = (-2.4, -0.3, 2.5) orders o[2] > o[1] > o[0], and the prior D = (0.64, 0.22, 0.14) starts heavily on generic s[0] with residual uncertainty. Because the enterprise cannot directly observe whether its model is genuinely defensible on its own book of business—only noisy evaluation and rubric signals arrive—it must infer whether it is generic, calibrating, or sovereign. In these illustrative transitions data preparation is pragmatically favored from s[0], training from s[1], and production refinement from s[2], while drift out of s[2] represents stale data and rubric review that keep the flywheel moving; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
D[3,1,type=float]       # Prior over initial hidden states: s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating, s[2]=sovereign specialized intelligence
E[3,type=float]         # Habit prior over actions: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production
s[3,1,type=float]       # Current hidden-state belief over s[0]=generic/moat-exposed, s[1]=data-ready reward model calibrating, s[2]=sovereign specialized intelligence
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=generic/moat-exposed, s'[1]=data-ready reward model calibrating, s'[2]=sovereign specialized intelligence
o[3,1,type=int]         # Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
u[1,type=int]           # Chosen action index: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production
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
# o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance.
# The likelihood is sharper on the gap state and confuses calibration with performance
# more often than it confuses either with a missing data/rubric setup.
A={
  (0.87, 0.22, 0.04),
  (0.10, 0.63, 0.13),
  (0.03, 0.15, 0.83)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating,
# s[2]=sovereign specialized intelligence.
# Action 0 = u[0] make data and rubrics AI-ready: strong s[0]->s[1] preparation path
#   (0.66 from s[0]), keeps calibration supplied from s[1] (0.52), and refreshes s[2] with drift.
# Action 1 = u[1] train proprietary reward model: weak without AI-ready data from s[0]
#   (0.56 stays s[0]), strongest s[1]->s[2] calibration path (0.50), and disturbs s[2].
# Action 2 = u[2] deploy and refine in production: premature from s[0] (0.66 stays s[0]),
#   gives partial progress from s[1] (0.42 to s[2]), and is strongest at maintaining s[2] (0.46).
B={
  ( (0.24, 0.18, 0.26),
    (0.66, 0.52, 0.38),
    (0.10, 0.30, 0.36) ),
  ( (0.56, 0.12, 0.22),
    (0.36, 0.38, 0.42),
    (0.08, 0.50, 0.36) ),
  ( (0.66, 0.16, 0.18),
    (0.28, 0.42, 0.36),
    (0.06, 0.42, 0.46) )
}

# C: log preferences that favor defensible specialized performance: o[0] < o[1] < o[2].
C={(-2.4, -0.3, 2.5)}

# D: start mostly on the generic, moat-exposed state while retaining uncertainty about calibration and sovereignty.
D={(0.64, 0.22, 0.14)}

# E: habit prior is fairly flat, tilting only slightly toward data preparation.
E={(0.36, 0.36, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=data and rubric gap, o[1]=specialization gains emerging,
# o[2]=defensible performance, and s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready
# with reward model calibrating, s[2]=sovereign specialized intelligence;
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=make data and rubrics AI-ready,
# u[1]=train proprietary reward model, u[2]=deploy and refine in production.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.4 q(o0 | u) - 0.3 q(o1 | u) + 2.5 q(o2 | u),
#   which rewards moves whose predicted observations approach o[2]=defensible performance.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.64, 0.22, 0.14) with E=(0.36, 0.36, 0.28):
#   u0: EU=-0.321, IG=0.336, neg-EFE=+0.015, q(pi=u0)=0.924
#   u1: EU=-0.566, IG=0.420, neg-EFE=-0.146, q(pi=u1)=0.071
#   u2: EU=-0.718, IG=0.418, neg-EFE=-0.300, q(pi=u2)=0.005
# Model-specific reading: at pure s[0] data preparation u[0] has the best EU (-0.52 vs -1.11 and -1.33);
# at s[1] training u[1] has the best EU (+0.59 vs +0.34 for u[2]); at s[2] production refinement u[2]
# has the best EU (+0.40). Over the 21x21 belief simplex all three actions are optimal on some
# region (74/90/67 grid beliefs), and deployment/refinement u[2] is IG-maximal on most grid beliefs
# (174/231; mean IG 0.373/0.418/0.424 for u0/u1/u2), while data preparation u[0] has the lowest mean
# IG. The policy is driven by pragmatic EU; the higher information gain of deployment is not the
# reason early data preparation is chosen.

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

Sovereign Enterprise Reward Model v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M08 (Angela Strange & James da Costa, Apps: "In 2027, enterprises will take back ownership of their intelligence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
