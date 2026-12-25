# GNN Model: Mutual-Consent Introduction Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A compact categorical Active Inference model of the mutual-consent introduction thesis in "Agents close the gap between people who should know each other", in which the decision maker is a personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction. Hidden state s[0] is overlap unsurfaced, s[1] is overlap identified with consent unconfirmed, and s[2] is mutual consent confirmed; observations o[0] are no overlap or a decline, o[1] are a one-sided or uncertain signal, and o[2] are a mutual yes. Actions u[0] run a standing background scan for overlaps, u[1] compare privately agent-to-agent, and u[2] make the introduction. The preference vector C = (-2.3, 0.1, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.68, 0.20, 0.12) starts mostly in the unsurfaced-overlap state reflecting how most useful connections are left to luck. Because the agent cannot directly observe whether the other person would say yes—only noisy comparison and consent signals arrive—it must infer whether an overlap exists, whether consent is one-sided, or whether both sides agree. In these illustrative transitions scanning is pragmatically favored from s[0], private comparison from s[1], and making the introduction from s[2], while stochastic drift back toward identified or unsurfaced overlap means consent can fray and the agent must keep verifying; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes
D[3,1,type=float]       # Prior over initial hidden states: s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed, s[2]=mutual consent confirmed
E[3,type=float]         # Habit prior over actions: u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction
s[3,1,type=float]       # Current hidden-state belief over s[0]=overlap unsurfaced, s[1]=overlap identified/consent unconfirmed, s[2]=mutual consent confirmed
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=overlap unsurfaced, s'[1]=overlap identified/consent unconfirmed, s'[2]=mutual consent confirmed
o[3,1,type=int]         # Observation: o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes
u[1,type=int]           # Chosen action index: u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction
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
# o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes.
# A one-sided signal is the noisiest observation and can arise from unsurfaced,
# partially identified, or confirmed states; mutual yes is more distinctive.
A={
  (0.83, 0.15, 0.05),
  (0.12, 0.68, 0.17),
  (0.05, 0.17, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed, s[2]=mutual consent confirmed.
# Action 0 = u[0] scan for overlaps: strongest s[0]->s[1] discovery route (0.68 from s[0]),
#   keeps identified overlap under review (0.44), and can dilute confirmed consent (0.26 to s[0]).
# Action 1 = u[1] compare privately agent-to-agent: weak from unsurfaced s[0] (0.54 stays s[0]),
#   strongest s[1]->s[2] consent route (0.52 from s[1]), and disturbs confirmed consent (0.42 to s[1]).
# Action 2 = u[2] make the introduction: premature from s[0]/s[1] often regresses (0.68 stays s[0];
#   0.32 to s[0] from s[1]), while maintaining mutual consent s[2] best (0.46) with consent drift.
B={
  ( (0.22, 0.20, 0.26),
    (0.68, 0.44, 0.38),
    (0.10, 0.36, 0.36) ),
  ( (0.54, 0.12, 0.24),
    (0.38, 0.36, 0.42),
    (0.08, 0.52, 0.34) ),
  ( (0.68, 0.32, 0.16),
    (0.26, 0.44, 0.38),
    (0.06, 0.24, 0.46) )
}

# C: log preferences that favor mutual consent: o[0] < o[1] < o[2].
C={(-2.3, 0.1, 2.4)}

# D: start heavily on the unsurfaced-overlap state while retaining uncertainty over identified overlap and consent.
D={(0.68, 0.20, 0.12)}

# E: habit prior leans slightly toward scanning, with meaningful compare and introduction weight.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=no overlap or decline, o[1]=one-sided or uncertain signal,
# o[2]=mutual yes, and s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed,
# s[2]=mutual consent confirmed; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.3 q(o0 | u) + 0.1 q(o1 | u) + 2.4 q(o2 | u),
#   which rewards moves whose predicted observations approach o[2]=mutual yes.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.68, 0.20, 0.12) with E=(0.40, 0.34, 0.26):
#   u0: EU=+0.011, IG=0.315, neg-EFE=+0.326, q(pi=u0)=0.990
#   u1: EU=-0.343, IG=0.389, neg-EFE=+0.046, q(pi=u1)=0.010
#   u2: EU=-0.673, IG=0.362, neg-EFE=-0.311, q(pi=u2)=0.000
# Model-specific reading: at pure s[0] scanning u[0] has the best EU (-0.12 vs -0.77 and -1.07);
# at s[1] private comparison u[1] has the best EU (+0.76 vs +0.34 for u[0]); at s[2] making the
# introduction u[2] has the best EU (+0.58 vs +0.23). Over the 21x21 belief simplex the pragmatic
# regions are 110/92/29 grid beliefs; introducing u[2] is not low-information—it has the widest
# predicted-state spread and is IG-maximal on most grid beliefs (137/231, mean IG 0.352/0.384/0.386
# for u0/u1/u2). The reason to withhold the introduction early is pragmatic EU at s[0] and s[1],
# not a low expected information gain. Because observations are noisy and transitions drift,
# posterior belief entropy can rise in a rollout; that is an expected side effect of horizon-1
# inference here, not deliberate option-keeping.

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

Mutual-Consent Introduction Agent v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M12 (Erik Torenberg, New Media: "Agents close the gap between people who should know each other").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
