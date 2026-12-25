# GNN Model: Mutual-Consent Introduction Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A compact categorical Active Inference model of the mutual-consent introduction thesis in "Agents close the gap between people who should know each other", in which the decision maker is a personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction. Hidden state s[0] is overlap unsurfaced, s[1] is overlap identified with consent unconfirmed, and s[2] is mutual consent confirmed; observations o[0] are no overlap or a decline, o[1] are a one-sided or uncertain signal, and o[2] are a mutual yes; actions u[0] scan for overlaps as a standing background job, u[1] compare privately agent-to-agent, and u[2] make the introduction. The preference vector C favors mutual consent o[2] > o[1] > o[0], and the prior D starts mostly in the unsurfaced-overlap state reflecting how most useful connections are left to luck. Because the agent cannot directly observe whether the other person would say yes—only noisy comparison and consent signals arrive—it must infer whether an overlap exists, whether consent is one-sided, or whether both sides agree. The redesigned transitions make action suitability belief-contingent: scanning is favored while overlap is unsurfaced, private agent-to-agent comparison is strongly favored once overlap is identified, and making the introduction is favored only once mutual consent is confirmed while premature introductions regress toward decline. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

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

# A: noisy readout of agent-to-agent match and consent signals; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes.
A={
  (0.82, 0.14, 0.04),
  (0.13, 0.70, 0.13),
  (0.05, 0.16, 0.83)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed, s[2]=mutual consent confirmed.
# Action 0 = u[0] scan for overlaps: strongest s[0]->s[1] discovery route, keeps s[1] under review, erodes s[2].
# Action 1 = u[1] compare privately agent-to-agent: modest from s[0], strongest s[1]->s[2] consent route, disturbs s[2].
# Action 2 = u[2] make the introduction: premature from s[0]/s[1] risks decline and regress, strongly maintains s[2].
B={
  ( (0.36, 0.15, 0.10),
    (0.58, 0.60, 0.45),
    (0.06, 0.25, 0.45) ),
  ( (0.55, 0.06, 0.15),
    (0.40, 0.32, 0.50),
    (0.05, 0.62, 0.35) ),
  ( (0.65, 0.40, 0.03),
    (0.28, 0.52, 0.10),
    (0.07, 0.08, 0.87) )
}

# C: log preferences that favor mutual consent: o[0] < o[1] < o[2].
C={(-2.3, 0.1, 2.3)}

# D: start heavily on the unsurfaced-overlap state while retaining uncertainty over identified overlap and consent.
D={(0.66, 0.22, 0.12)}

# E: habit prior leans toward broad scanning.
E={(0.44, 0.34, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=no overlap or decline, o[1]=one-sided or uncertain signal,
# o[2]=mutual yes, and s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed,
# s[2]=mutual consent confirmed; B[u, s_next, s_prev] = P(s_next | s_prev, u) for
# u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards moves whose predicted observations approach o[2]=mutual yes.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards scanning and private comparison that distinguish real overlap from a one-sided signal.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: while belief favors s[0], scanning u[0] beats early comparison u[1] and
# premature introduction u[2]; once s[1] is credible, private comparison u[1] is strongly preferred;
# once s[2] is credible, making the introduction u[2] maintains mutual consent.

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

Mutual-Consent Introduction Agent v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M12 (Erik Torenberg, New Media: "Agents close the gap between people who should know each other").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
