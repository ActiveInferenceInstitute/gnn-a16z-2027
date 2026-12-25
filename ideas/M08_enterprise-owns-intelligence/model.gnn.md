# GNN Model: Sovereign Enterprise Reward Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Sovereign Enterprise Reward Model

## ModelAnnotation

A compact categorical Active Inference model of the enterprise-ownership thesis in "In 2027, enterprises will take back ownership of their intelligence", in which the decision maker is an enterprise AI lead, working with a vertical AI partner, deciding how to build and deploy intelligence on the company's proprietary data. Hidden state s tracks the enterprise's position: s[0] is generic and moat-exposed, s[1] is a proprietary reward model in calibration, and s[2] is sovereign specialized intelligence. Observations o are noisy readouts of program evidence: o[0] is a data and rubric gap, o[1] is specialization gains emerging, and o[2] is defensible performance on the company's own tasks. Actions u are u[0] share data or rent generic AI, u[1] build a proprietary reward model, and u[2] deploy and refine in production. C prefers defensible specialized performance (o[2] > o[1] > o[0]); D starts heavily on the generic, moat-exposed state because enterprises still hold unreplicated data but lack AI-ready inputs and success rubrics. Because the enterprise cannot directly observe whether its moat is protected or its reward model is truly calibrated, it must infer its position from noisy evidence and adapt: build a proprietary reward model while generic, deploy and refine once calibration is credible, and avoid renting generic capability that erodes the moat. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=gap, o[1]=emerging gains, o[2]=defensible performance
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=generic/moat-exposed, s[1]=reward model in calibration, s[2]=sovereign specialized intelligence
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
u[1,type=int]           # u[0]=share data or rent generic AI, u[1]=build proprietary reward model, u[2]=deploy and refine in production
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

# A: noisy readout of enterprise specialization evidence; columns are P(o | s) and sum to 1.
# o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance.
A={
  (0.78, 0.15, 0.05),
  (0.16, 0.68, 0.15),
  (0.06, 0.17, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = share data or rent generic AI, u[1] = build proprietary reward model,
# u[2] = deploy and refine in production.
B={
  ( (0.75, 0.45, 0.40),
    (0.20, 0.35, 0.35),
    (0.05, 0.20, 0.25) ),
  ( (0.18, 0.06, 0.12),
    (0.70, 0.22, 0.38),
    (0.12, 0.72, 0.50) ),
  ( (0.55, 0.18, 0.04),
    (0.35, 0.42, 0.30),
    (0.10, 0.40, 0.66) )
}

# C: log preferences that favor defensible specialized performance: o[0] < o[1] < o[2].
C={(-2.5, -0.1, 2.3)}

# D: start heavily on the generic, moat-exposed state.
D={(0.62, 0.24, 0.14)}

# E: habit prior tilts toward renting generic capability.
E={(0.40, 0.36, 0.24)}

## Equations

# Model-specific generative model (M08):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=defensible performance.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Renting generic AI is dominated because it
# keeps or returns the enterprise to the moat-exposed state; building the
# proprietary reward model is optimal while generic, and production deployment
# with in-house feedback is optimal once calibration is credible.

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

Sovereign Enterprise Reward Model v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M08 (Angela Strange & James da Costa, Apps: "In 2027, enterprises will take back ownership of their intelligence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
