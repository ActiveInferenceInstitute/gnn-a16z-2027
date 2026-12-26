# GNN Model: Sovereign Enterprise Reward Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Sovereign Enterprise Reward Model

## ModelAnnotation

An enterprise AI lead, working with a vertical AI partner, chooses how to convert proprietary data and employee judgment into sovereign specialized intelligence: make data and rubrics AI-ready (u0), train the proprietary reward model (u1), or deploy and refine in production (u2). Hidden states are s0 generic and moat-exposed, s1 data and rubrics AI-ready with a reward model calibrating, and s2 sovereign specialized intelligence. Observations are noisy evaluation signals: o0 a data and rubric gap, o1 specialization gains emerging, and o2 defensible performance, where prompt-tuned generic models can look specialized (o1 at s0 0.36) and calibration on the company's own rubric can overfit and read as defensible performance (o2 at s1 0.42). Preferences C = (-2.25, -0.20, 2.40) rank o2 above o1 above o0; prior D = (0.58, 0.28, 0.14) starts heavily on generic s0 with residual calibration and sovereignty, and habit E = (0.44, 0.32, 0.24) tilts toward data/rubric preparation. Transitions encode the essay's mechanism: data and rubric preparation moves s0 into calibration, reward-model training without AI-ready data and employee rubrics wastes effort at s0 while converting calibration more strongly into sovereignty and disturbing deployed models at s2, and production deployment holds sovereignty while stale data and rubrics pull it back. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating, s[2]=sovereign specialized intelligence
s_prime[3,1,type=float] # Predicted next-state belief over the same three ownership states
o[3,1,type=int]         # Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance
u[1,type=int]           # Action: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production
π[3,type=float]         # Policy over u[0..2]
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

# A[o,s] = P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# Enterprise evaluation signals are optimistic-prone: generic s0 emits o1 0.36
# when prompt tuning looks like specialization, o0 0.58, and o2 only 0.06;
# calibrating s1 emits o2 0.42 because the reward model is tested on the same
# rubric it is fit to (overfitting risk), with o1 0.40 and o0 0.18; sovereign
# s2 emits o2 0.74 with o1 0.20 and o0 0.06. Rows: o[0]=data and rubric gap,
# o[1]=specialization gains emerging, o[2]=defensible performance.
# Columns: s[0]=generic/moat-exposed, s[1]=data-ready reward model calibrating, s[2]=sovereign specialized intelligence.
A={
  (0.58, 0.18, 0.06),
  (0.36, 0.40, 0.20),
  (0.06, 0.42, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = make data and rubrics AI-ready: the route out of generic s0
#   (s1 0.62, s0 0.30, s2 0.08); from s1 it keeps calibration supplied (s1 0.56,
#   s2 0.34, s0 0.10); at s2 refreshing data and rubrics maintains sovereignty
#   with some drift (s2 0.60, s1 0.34, s0 0.06).
# Action u[1] = train proprietary reward model: training without AI-ready data
#   and employee rubrics wastes effort at s0 (s0 0.68, s1 0.24, s2 0.08); from
#   s1 it calibrates the reward model on the company's own book of business more
#   strongly (s2 0.56, s1 0.36, s0 0.08); at s2 retraining disturbs the deployed
#   model (s1 0.46, s2 0.44, s0 0.10).
# Action u[2] = deploy and refine in production: premature from s0 (s0 0.74,
#   s1 0.20, s2 0.06); from s1 production feedback partially helps (s1 0.48,
#   s2 0.38, s0 0.14); at s2 production deployment and feedback keep the model
#   sovereign (s2 0.74, s1 0.22, s0 0.04).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.30, 0.10, 0.06),
    (0.62, 0.56, 0.34),
    (0.08, 0.34, 0.60) ),
  ( (0.68, 0.08, 0.10),
    (0.24, 0.36, 0.46),
    (0.08, 0.56, 0.44) ),
  ( (0.74, 0.14, 0.04),
    (0.20, 0.48, 0.22),
    (0.06, 0.38, 0.74) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; a data and rubric gap is heavily
# penalized, emerging specialization gains are mildly negative, and defensible
# specialized performance carries the large positive payoff.
C={(-2.25, -0.20, 2.40)}

# D: start mostly on the generic, moat-exposed state while retaining uncertainty
# about calibration and sovereignty.
D={(0.58, 0.28, 0.14)}

# E: habit prior tilts toward preparing data and rubrics, the enterprise's first
# practical response to weak AI performance.
E={(0.44, 0.32, 0.24)}

## Equations

# Generative model over enterprise intelligence ownership:
#   s_t in {s0 generic/moat-exposed, s1 data/rubrics ready and reward model calibrating, s2 sovereign specialized intelligence}
#   o_t in {o0 data and rubric gap, o1 specialization gains emerging, o2 defensible performance}
#   u_t in {u0 make data/rubrics AI-ready, u1 train proprietary reward model, u2 deploy and refine in production}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    Data/rubric preparation u0 moves generic s0 into calibration s1, reward-model
#    training u1 wastes effort without AI-ready data at s0, converts calibration
#    into sovereignty more strongly from s1 (s2 0.56), and disturbs a deployed
#    model at s2; production deployment/refinement u2 holds sovereignty at s2.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Because s1 emits o2 0.42 under rubric overfitting and s0 emits o1 0.36,
#    defensibility on the company's own book of business must be inferred across trials.
#
# 3. Pragmatic term, expected utility of sovereign performance with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.25 q(o0 | u) - 0.20 q(o1 | u) + 2.40 q(o2 | u).
#    Defensible specialized performance dominates; data/rubric gaps are costly.
#
# 4. Epistemic term, expected state information gain about ownership state:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Transitions across generic, calibrating, and sovereign
#    states make evaluation outcomes informative about actual defensibility.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.44, 0.32, 0.24), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a generic belief favors preparing data/rubrics u0,
# a calibrating belief favors training the reward model u1, and a sovereign
# belief favors production deployment and refinement u2. Exact t=0/t=1 worked
# values are generated from these committed parameters in
# evidence/worked_examples/M08.json and the manuscript table, not hand-copied here.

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

Sovereign Enterprise Reward Model v5 - GNN representation of a16z Big Ideas 2027 idea M08 (Angela Strange & James da Costa, Apps: "In 2027, enterprises will take back ownership of their intelligence").
v5.0.0 scholarship enrichment: reward-model training without AI-ready data and employee-defined rubrics now wastes more effort at the generic state, conversion from calibration improves, and retraining disturbs a deployed model slightly more.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
