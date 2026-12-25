# GNN Model: Sovereign Enterprise Reward Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Sovereign Enterprise Reward Model

## ModelAnnotation

A compact categorical Active Inference model of the enterprise-ownership thesis in "In 2027, enterprises will take back ownership of their intelligence", in which the decision maker is an enterprise AI lead, working with a vertical AI partner, deciding how to build and deploy intelligence on the company's proprietary data. Hidden state s[0] is generic and moat-exposed, s[1] is a proprietary reward model in calibration, and s[2] is sovereign specialized intelligence; observations o[0] are a data and rubric gap, o[1] are specialization gains emerging, and o[2] is defensible performance; actions u[0] share data or rent generic AI, u[1] build a proprietary reward model, and u[2] deploy and refine in production. The preference vector C favors defensible specialized performance o[2] > o[1] > o[0], and the prior D starts mostly in the generic moat-exposed state s[0] with residual uncertainty. Because the enterprise cannot directly observe whether its model is genuinely defensible on its own book of business—only noisy evaluation and rubric signals arrive—it must infer whether it is still generic, calibrating, or sovereign. The redesigned transitions make action suitability belief-contingent: building a reward model is favored from the generic state, production deployment and refinement is favored once calibration begins, and sharing data or renting generic AI erodes progress from every state. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
D[3,1,type=float]       # Prior over initial hidden states: s[0]=generic/moat-exposed, s[1]=proprietary reward model in calibration, s[2]=sovereign specialized intelligence
E[3,type=float]         # Habit prior over actions: u[0]=share data or rent generic AI, u[1]=build proprietary reward model, u[2]=deploy and refine in production
s[3,1,type=float]       # Current hidden-state belief over s[0]=generic/moat-exposed, s[1]=reward model in calibration, s[2]=sovereign specialized intelligence
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=generic/moat-exposed, s'[1]=reward model in calibration, s'[2]=sovereign specialized intelligence
o[3,1,type=int]         # Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
u[1,type=int]           # Chosen action index: u[0]=share data or rent generic AI, u[1]=build proprietary reward model, u[2]=deploy and refine in production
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

# A: noisy readout of enterprise specialization evidence; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance.
A={
  (0.80, 0.15, 0.05),
  (0.14, 0.70, 0.16),
  (0.06, 0.15, 0.79)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=generic/moat-exposed, s[1]=reward model in calibration, s[2]=sovereign specialized intelligence.
# Action 0 = u[0] share data or rent generic AI: keeps or returns to generic s[0], erodes calibration/sovereignty.
# Action 1 = u[1] build proprietary reward model: strong s[0]->s[1] calibration path, moderate s[1]->s[2], disturbs s[2].
# Action 2 = u[2] deploy and refine in production: premature from s[0], strongest s[1]->s[2] path, maintains s[2].
B={
  ( (0.90, 0.45, 0.20),
    (0.08, 0.50, 0.35),
    (0.02, 0.05, 0.45) ),
  ( (0.48, 0.12, 0.18),
    (0.47, 0.58, 0.52),
    (0.05, 0.30, 0.30) ),
  ( (0.78, 0.20, 0.04),
    (0.18, 0.35, 0.12),
    (0.04, 0.45, 0.84) )
}

# C: log preferences that favor defensible specialized performance: o[0] < o[1] < o[2].
C={(-2.3, -0.1, 2.2)}

# D: start mostly on the generic, moat-exposed state while retaining uncertainty about calibration and sovereignty.
D={(0.67, 0.21, 0.12)}

# E: habit prior tilts toward renting generic capability.
E={(0.44, 0.32, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=data and rubric gap, o[1]=specialization gains emerging,
# o[2]=defensible performance, and s[0]=generic/moat-exposed, s[1]=reward model in calibration,
# s[2]=sovereign specialized intelligence; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=share data or rent generic AI, u[1]=build proprietary reward model, u[2]=deploy and refine in production.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards moves whose predicted observations approach o[2]=defensible performance.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards evaluation that separates generic, calibrating, and sovereign states.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: from s[0], building the proprietary reward model u[1] beats renting u[0]
# and premature deployment u[2]; from s[1], deployment u[2] is strongest; from s[2], u[2] maintains
# sovereignty while u[0] erodes the moat.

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

Sovereign Enterprise Reward Model v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M08 (Angela Strange & James da Costa, Apps: "In 2027, enterprises will take back ownership of their intelligence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
