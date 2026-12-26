# GNN Model: Phase-Infinity Evidence Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

A categorical Active Inference model of Julie Yoo's Phase ∞ science-plus-services convergence idea, in which the decision maker is a healthcare product or services company leader deciding whether to keep a siloed product handoff, mine real-world health data, or build the Phase ∞ evidence bridge. Hidden state s[0] is a siloed handoff, s[1] is real-world signal captured, and s[2] is a perpetual evidence-generation machine; observations o[0] are a blind handoff, o[1] is a real-world signal, and o[2] is validated real-world evidence. Actions u[0] keep siloed handoff (preserving the approved product-to-care handoff and existing direct-to-patient channels without new evidence infrastructure), u[1] mine real-world data with consent, security, and privacy, and u[2] build the Phase ∞ bridge embedding research in everyday care; premature bridge-building from a siloed start mostly stalls (u[2] s[0]->s[0] 0.70), but once real-world signal is captured it converts strongly into a perpetual evidence loop (u[2] s[1]->s[2] 0.72). Readouts are noisy: real-world signals can appear in a siloed state through existing direct-to-patient channels (o[1] 0.24 in s[0]), validated evidence is rare even after signal capture until endpoints are embedded (o[2] 0.07 in s[1]), and even a perpetual evidence machine can look blind when consent or endpoints fail (o[0] 0.20 in s[2]) while still often showing real-world signal (o[1] 0.18). The log-preference vector C = (-1.7, 0.35, 1.75) favors validated real-world evidence over real-world signal over blind handoff, the prior D = (0.68, 0.20, 0.12) starts mostly siloed, and the habit prior E = (0.50, 0.24, 0.26) tilts toward the familiar siloed handoff; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses, o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded)
D[3,1,type=float]       # Prior over initial hidden states: s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance, s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints
E[3,type=float]         # Habit prior over actions: u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure, u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care
s[3,1,type=float]       # Current hidden-state belief over s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance, s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses, o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded)
u[1,type=int]           # Chosen action index: u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure, u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care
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
# o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence.
# Existing direct-to-patient channels can surface real-world signal even from a siloed s0
# (o[1] 0.24 in s0), while validated evidence is rare after mere signal capture until endpoints
# are embedded (o[2] 0.07 in s1). Even a perpetual evidence machine can produce blind-handoff
# failures when consent or endpoints fail (o[0] 0.20 in s2) and shows real-world signal 0.18.
A={
  (0.68, 0.22, 0.20),
  (0.24, 0.71, 0.18),
  (0.08, 0.07, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=siloed handoff, s[1]=real-world signal captured, s[2]=perpetual evidence-generation machine.
# u[0] keep siloed handoff: existing direct-to-patient handoff slowly surfaces signal from s0
#   (s0 0.50, s1 0.42, s2 0.08), but without active inquiry s1 loses momentum (s0 0.46, s1 0.34,
#   s2 0.20) and a perpetual loop decays from s2 (s0 0.30, s1 0.56, s2 0.14).
# u[1] mine real-world data: consent and endpoint setup is slow from siloed s0 (s0 0.58, s1 0.36,
#   s2 0.06), sustains captured signal s1 partially (s1 0.34, s2 0.52, s0 0.14), and keeps a
#   perpetual loop fed with fresh data and new hypotheses from s2 (s2 0.50, s1 0.44, s0 0.06).
# u[2] build the Phase ∞ bridge: premature from s0 without endpoints or partners (s0 0.70, s1 0.22,
#   s2 0.08), converts captured signal s1 strongly into s2 (s2 0.72, s1 0.18, s0 0.10), and
#   sustains the bridge infrastructure modestly from s2 (s2 0.54, s1 0.30, s0 0.16).
B={
  ( (0.50, 0.46, 0.30),
    (0.42, 0.34, 0.56),
    (0.08, 0.20, 0.14) ),
  ( (0.58, 0.14, 0.06),
    (0.36, 0.34, 0.44),
    (0.06, 0.52, 0.50) ),
  ( (0.70, 0.10, 0.16),
    (0.22, 0.18, 0.30),
    (0.08, 0.72, 0.54) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-1.70, 0.35, 1.75)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.68, 0.20, 0.12)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.50, 0.24, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses,
# o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded); s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance,
# s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure,
# u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -1.70 q(o0 | u) + 0.35 q(o1 | u) + 1.75 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.50, 0.24, 0.26)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: keeping the siloed handoff u[0] is a low-cost baseline with existing direct-to-patient
# channels when belief is strongly s[0]; building the Phase ∞ bridge u[2] converts captured signal
# s[1] into a perpetual evidence loop s[2]; mining real-world data u[1] keeps the loop fed with
# fresh data and new hypotheses from s[2].
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M16.json and the manuscript table.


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

Phase-Infinity Evidence Loop v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M16 (Julie Yoo, Bio + Health: "Phase ∞: The science + services convergence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
