# GNN Model: Mutual-Consent Introduction Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A categorical Active Inference model of Erik Torenberg's agent-mediated introductions idea, in which the decision maker is a personal introduction agent deciding how to advance a potential connection under scarce attention. Hidden state s[0] is overlap unsurfaced, s[1] is overlap identified with consent unconfirmed, and s[2] is mutual consent confirmed; observations o[0] are no overlap or decline, o[1] is a one-sided or uncertain signal, and o[2] is a mutual yes. Actions u[0] scan for overlaps in the background, u[1] compare privately agent-to-agent, and u[2] make the introduction; premature introductions from an unsurfaced or unconfirmed overlap are more likely to produce decline and trust damage (u[2] s[0]->s[0] 0.78, s[1]->s[0] 0.42), while confirmed consent turns an introduction into a durable connection (s[2]->s[2] 0.64). Because silence and polite interest are conflated across states, one-sided signals are noisy everywhere (o[1] 0.68 in s1) and genuine mutual yes is rare before confirmation (o[2] 0.06 in s1), so a promising overlap is never permission to introduce. The log-preference vector C = (-2.4, 0.05, 2.5) penalizes no-overlap or decline and rewards mutual yes, the prior D = (0.66, 0.22, 0.12) starts with most overlaps unsurfaced, and the habit prior E = (0.40, 0.25, 0.35) favors familiar scanning and direct intros over the novel private agent-to-agent comparison; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=no overlap or decline: goals do not overlap, or one side declines or goes silent, o[1]=one-sided or uncertain signal: promising overlap with only one side's interest known, o[2]=mutual yes: both agents privately confirm both people would welcome the intro
D[3,1,type=float]       # Prior over initial hidden states: s[0]=overlap unsurfaced: two people might benefit from knowing each other but have not been matched, s[1]=overlap identified but consent unconfirmed: mutual interest is not yet known, s[2]=mutual consent confirmed: both agents confirm each person would welcome the introduction
E[3,type=float]         # Habit prior over actions: u[0]=scan for overlaps as a standing background job across work context and networks, u[1]=compare privately agent-to-agent, checking what each person wants before either is contacted, u[2]=make the introduction once both sides would say yes, and learn from the outcome
s[3,1,type=float]       # Current hidden-state belief over s[0]=overlap unsurfaced: two people might benefit from knowing each other but have not been matched, s[1]=overlap identified but consent unconfirmed: mutual interest is not yet known, s[2]=mutual consent confirmed: both agents confirm each person would welcome the introduction
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=no overlap or decline: goals do not overlap, or one side declines or goes silent, o[1]=one-sided or uncertain signal: promising overlap with only one side's interest known, o[2]=mutual yes: both agents privately confirm both people would welcome the intro
u[1,type=int]           # Chosen action index: u[0]=scan for overlaps as a standing background job across work context and networks, u[1]=compare privately agent-to-agent, checking what each person wants before either is contacted, u[2]=make the introduction once both sides would say yes, and learn from the outcome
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
# One-sided signals dominate identified but unconfirmed overlap (o[1] 0.68 in s1) and leak into the
# other states (0.28 in s0, 0.24 in s2). Genuine mutual yes is rare before confirmation (o[2] 0.06
# in s1) yet confirmed consent can still meet a decline or cold feet (o[0] 0.06 in s2), while
# unsurfaced overlap also rarely shows mutual yes (0.06) and often shows no overlap (0.66).
A={
  (0.66, 0.26, 0.06),
  (0.28, 0.68, 0.24),
  (0.06, 0.06, 0.70)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed, s[2]=mutual consent confirmed.
# u[0] scan for overlaps: strongest s0->s1 discovery route (s1 0.58, s0 0.34, s2 0.08),
#   keeps identified overlap under review without confirming consent (s1 0.58, s2 0.12),
#   and dilutes confirmed consent with competing attention from s2 (s2 0.44, s1 0.40, s0 0.16).
# u[1] compare privately agent-to-agent: noisy from unsurfaced s0 (s0 0.52, s1 0.36, s2 0.12),
#   is the strongest s1->s2 consent-confirmation route (s2 0.58, s1 0.30), and over-checking
#   confirmed s2 reintroduces doubt (s2 0.44, s1 0.38, s0 0.18).
# u[2] make the introduction: premature from s0 risks decline and trust damage (s0 0.78, s2 0.06),
#   one-sided from s1 risks decline or fizzle (s0 0.42, s1 0.40, s2 0.18), and from confirmed
#   mutual consent s2 the intro lands (s2 0.64, s1 0.24, s0 0.12).
B={
  ( (0.34, 0.30, 0.16),
    (0.58, 0.58, 0.40),
    (0.08, 0.12, 0.44) ),
  ( (0.52, 0.12, 0.18),
    (0.36, 0.30, 0.38),
    (0.12, 0.58, 0.44) ),
  ( (0.78, 0.42, 0.12),
    (0.16, 0.40, 0.24),
    (0.06, 0.18, 0.64) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-2.40, 0.05, 2.50)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.40, 0.25, 0.35)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=no overlap or decline: goals do not overlap, or one side declines or goes silent, o[1]=one-sided or uncertain signal: promising overlap with only one side's interest known,
# o[2]=mutual yes: both agents privately confirm both people would welcome the intro; s[0]=overlap unsurfaced: two people might benefit from knowing each other but have not been matched,
# s[1]=overlap identified but consent unconfirmed: mutual interest is not yet known, s[2]=mutual consent confirmed: both agents confirm each person would welcome the introduction.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=scan for overlaps as a standing background job across work context and networks,
# u[1]=compare privately agent-to-agent, checking what each person wants before either is contacted, u[2]=make the introduction once both sides would say yes, and learn from the outcome.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.40 q(o0 | u) + 0.05 q(o1 | u) + 2.50 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.40, 0.25, 0.35)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: scanning u[0] surfaces candidate overlaps from s[0]; private agent-to-agent
# comparison u[1] confirms mutual consent from s[1]; making the introduction u[2] realizes and
# maintains confirmed consent s[2], while premature introductions risk decline and trust damage.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M12.json and the manuscript table.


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

Mutual-Consent Introduction Agent v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M12 (Erik Torenberg, New Media: "Agents close the gap between people who should know each other").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
