# GNN Model: Bio-Computing Validation Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bio-Computing Validation Gate

## ModelAnnotation

A categorical Active Inference model of Guy Wuollet's bio-computing commercialization idea, in which the decision maker is a bio-computing platform or venture lead deciding whether to sustain and stabilize living neuron cultures, validate them in drug discovery, or scale toward a new computing architecture. Hidden state s[0] is a fragile tissue demo, s[1] is a viable large-scale assay, and s[2] is a commercial bio-computing architecture; observations o[0] are viability failure, o[1] is a validation signal, and o[2] is commercial traction. Actions u[0] sustain and stabilize cultures, u[1] validate in drug discovery and testing, and u[2] scale toward a new architecture. Living things die, so viability failures still occur at commercial scale (o[0] 0.16 in s[2]) and short-lived demos can still produce a validation signal (o[1] 0.26 in s[0]) or premature traction claim (o[2] 0.10 in s[0]); viable assays mostly yield validation signal (o[1] 0.74 in s[1]) and only rarely commercial traction (o[2] 0.04), while commercial architecture confirms traction in o[2] 0.64 of readouts. The log-preference vector C = (-2.2, 0.3, 2.3) favors commercial traction over validation signal over viability failure, the prior D = (0.66, 0.22, 0.12) starts mostly in the fragile tissue-demo state, and the habit prior E = (0.46, 0.24, 0.30) favors the operational default of sustaining cultures; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=viability failure: tissue dies or oxidation and manufacturing limits prevent sustained operation, o[1]=validation signal: viable neuron cultures produce useful assay results and early commercial traction, o[2]=commercial traction: commercial deployment or credible progress toward a transistor-supplanting architecture
D[3,1,type=float]       # Prior over initial hidden states: s[0]=fragile tissue demo: neurons grow on chips but cultures are short-lived and microfluidics/bio-manufacturing immature, s[1]=viable large-scale assay: tissue samples exceeding 100M neurons remain viable for drug discovery and testing, s[2]=commercial bio-computing architecture: commercial traction and a credible path to a new computing architecture
E[3,type=float]         # Habit prior over actions: u[0]=sustain and stabilize cultures through microfluidics and bio-manufacturing, u[1]=validate in drug discovery and testing using neuron-on-chip tissue assays, u[2]=scale toward a new bio-computing architecture
s[3,1,type=float]       # Current hidden-state belief over s[0]=fragile tissue demo: neurons grow on chips but cultures are short-lived and microfluidics/bio-manufacturing immature, s[1]=viable large-scale assay: tissue samples exceeding 100M neurons remain viable for drug discovery and testing, s[2]=commercial bio-computing architecture: commercial traction and a credible path to a new computing architecture
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=viability failure: tissue dies or oxidation and manufacturing limits prevent sustained operation, o[1]=validation signal: viable neuron cultures produce useful assay results and early commercial traction, o[2]=commercial traction: commercial deployment or credible progress toward a transistor-supplanting architecture
u[1,type=int]           # Chosen action index: u[0]=sustain and stabilize cultures through microfluidics and bio-manufacturing, u[1]=validate in drug discovery and testing using neuron-on-chip tissue assays, u[2]=scale toward a new bio-computing architecture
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
# o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction.
# Living cultures can crash even at commercial s2 (o[0] 0.16), and short-lived demos can produce
# a validation signal (o[1] 0.26 in s0) or premature traction claim (o[2] 0.10 in s0). Viable
# assays yield validation signal most often (o[1] 0.74 in s1) and rarely commercial traction
# (o[2] 0.04), while commercial architecture confirms traction in o[2] 0.64 of readouts and
# validation signals remain at o[1] 0.20.
A={
  (0.64, 0.22, 0.16),
  (0.26, 0.74, 0.20),
  (0.10, 0.04, 0.64)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=fragile tissue demo, s[1]=viable large-scale assay, s[2]=commercial bio-computing architecture.
# u[0] sustain and stabilize cultures: matures fragile s0 toward viable s1 (s1 0.56, s0 0.36, s2 0.08),
#   holds viable s1 (s1 0.64, s0 0.20, s2 0.16), and maintains commercial s2 modestly (s2 0.44, s1 0.40).
# u[1] validate in drug discovery and testing: premature from fragile s0 (s0 0.58, s1 0.32, s2 0.10),
#   converts viable s1 toward commercial traction (s2 0.46, s1 0.40, s0 0.14), and sustains
#   commercial s2 through contracts and revenue (s2 0.42, s1 0.46, s0 0.12).
# u[2] scale toward a new architecture: kills fragile cultures from s0 (s0 0.72, s1 0.18, s2 0.10),
#   converts viable s1 strongly to commercial s2 (s2 0.66, s1 0.26, s0 0.08), and erodes s2 when
#   repeated without maintenance (s1 0.46, s2 0.32, s0 0.22).
B={
  ( (0.36, 0.20, 0.16),
    (0.56, 0.64, 0.40),
    (0.08, 0.16, 0.44) ),
  ( (0.58, 0.10, 0.12),
    (0.32, 0.40, 0.46),
    (0.10, 0.50, 0.42) ),
  ( (0.72, 0.08, 0.22),
    (0.18, 0.26, 0.46),
    (0.10, 0.66, 0.32) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-2.20, 0.30, 2.30)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.46, 0.24, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=viability failure: tissue dies or oxidation and manufacturing limits prevent sustained operation, o[1]=validation signal: viable neuron cultures produce useful assay results and early commercial traction,
# o[2]=commercial traction: commercial deployment or credible progress toward a transistor-supplanting architecture; s[0]=fragile tissue demo: neurons grow on chips but cultures are short-lived and microfluidics/bio-manufacturing immature,
# s[1]=viable large-scale assay: tissue samples exceeding 100M neurons remain viable for drug discovery and testing, s[2]=commercial bio-computing architecture: commercial traction and a credible path to a new computing architecture.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=sustain and stabilize cultures through microfluidics and bio-manufacturing,
# u[1]=validate in drug discovery and testing using neuron-on-chip tissue assays, u[2]=scale toward a new bio-computing architecture.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.20 q(o0 | u) + 0.30 q(o1 | u) + 2.30 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.46, 0.24, 0.30)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: sustaining cultures u[0] is the survival move from fragile s[0]; scaling u[2] is the
# pragmatic conversion from viable assay s[1] to commercial s[2] but backfires on fragile tissue;
# validation u[1] sustains commercial traction at s[2] through contracts and revenue.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M15.json and the manuscript table.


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

Bio-Computing Validation Gate v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M15 (Guy Wuollet, Frontier: "We’ll see early commercial applications of bio-computing").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
