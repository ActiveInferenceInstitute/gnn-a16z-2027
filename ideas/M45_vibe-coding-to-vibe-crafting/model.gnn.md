# GNN Model: Taste-Details Craft Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Taste-Details Craft Loop

## ModelAnnotation

A compact categorical Active Inference model of the shift from vibe-coding to vibe-crafting in "We move from vibe-coding to vibe-crafting". The decision maker is an AI-assisted maker choosing among accepting and shipping the current draft (u0), pushing the model out of its default register (u1), and carving and finishing details (u2). Hidden states track the draft's position in the craft loop: default AI output (s0), details in progress (s1), and crafted work (s2), which are not directly observed and must be inferred from noisy signals of slop (o0), iteration (o1), and finished craft (o2). Preference C favors o2 over o1 over o0, and prior D starts with most mass on the default output register. The transition tensor makes the next craft move state-contingent: pushing the model advances default output into details in progress, carving and finishing advances details into crafted work, and accepting and shipping best sustains crafted work while occasionally starting the next draft. The expected policy therefore pushes, then carves, then ships, and returns to pushing when a new default draft appears; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: action u[0..2], next state, previous state
C[3,type=float]         # Log-preference vector over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current belief: s[0]=default AI output, s[1]=details in progress, s[2]=crafted work
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation: o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal
u[1,type=int]           # Action: u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details
π[3,type=float]         # Policy over the three actions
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

# State semantics: s[0]=default AI output, s[1]=details in progress, s[2]=crafted work.
# Observation semantics (rows of A and entries of C): o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal.
# Action semantics (slices of B and entries of E): u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details.

# A[o, s] = P(o | s); rows are observations o[0..2], columns are hidden states s[0..2],
# and every column sums to 1. Craft signals are noisy: default output can show partial
# iteration, and in-progress details can read as either slop or finished craft.
A={
  (0.80, 0.15, 0.05),
  (0.13, 0.68, 0.22),
  (0.07, 0.17, 0.73)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Accepting and shipping (u0) is best on crafted work, sustaining s2
# and sometimes starting a new default draft (0.15 from s2); pushing the model (u1) is best
# from default output, moving it into details in progress; carving and finishing (u2) is best
# from details in progress, moving the draft into crafted work. Using a move at the wrong
# stage is mostly ineffective or risks regressing the draft.
B={
  ( (0.85, 0.30, 0.15),
    (0.12, 0.55, 0.03),
    (0.03, 0.15, 0.82) ),
  ( (0.45, 0.15, 0.12),
    (0.50, 0.60, 0.40),
    (0.05, 0.25, 0.48) ),
  ( (0.70, 0.04, 0.05),
    (0.25, 0.44, 0.37),
    (0.05, 0.52, 0.58) )
}

# C: log-preferences over observations o[0..2]; ordering is slop < iteration < finished craft.
C={(-1.9, -0.1, 1.8)}

# D: prior over initial hidden states s[0..2]; starts in the model's default output register.
D={(0.60, 0.30, 0.10)}

# E: habit prior over actions u[0..2]; leans toward accepting the model's default output.
E={(0.45, 0.30, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=default output, s[1]=details in progress, s[2]=crafted work
# to o[0]=slop, o[1]=iteration, o[2]=finished craft, and B[u,s',s] = P(s_next | s_prev, u)
# for u[0]=accept and ship, u[1]=push out of default, u[2]=carve and finish details.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) ∝ exp( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Pragmatic value (expected utility over craft signals):
#   EU(u) = sum_o q(o | u) C[o], with C ordering o[2] > o[1] > o[0].
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16:
#   q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) / sum_v E[v] exp(gamma * neg-EFE(v)).
# Reading: EU pulls the maker toward finished craft (s2, o2), while IG keeps pushing and
# carving informative when the maker is unsure whether a draft is still generic output or
# already has deliberate details; the selected policy should push from default output,
# carve while details are in progress, and accept and ship once the work reads as crafted.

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

Taste-Details Craft Loop v2 - refined Active Inference GNN representation of a16z Big Ideas 2027 idea M45 (Robert Hackett: "We move from vibe-coding to vibe-crafting").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
