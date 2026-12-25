# GNN Model: Media-Cycle Position Tracker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Media-Cycle Position Tracker

## ModelAnnotation

A compact categorical Active Inference model of the media-cycle thesis in "New media gets old (and that's a good thing)". The decision maker is a media creator or strategy lead choosing among riding the current format (u0), explaining and democratizing it (u1), and recycling or pioneering the format's next cycle (u2). Hidden states track the format's unobserved cycle position: emerging (s0), at the cycle apex (s1), and democratized and renewed (s2), inferred from noisy observations of novelty (o0), apex saturation (o1), and democratization and renewal (o2). Preference C favors o2 over o1 over o0, consistent with the essay's claim that getting old is good, while prior D places most mass on the apex because 2027 is predicted to mark the current new media cycle's apex. The transition tensor makes the appropriate move state-contingent: riding grows an emerging format toward the apex, explaining and democratizing turns apex saturation into renewed accessibility, and recycling and pioneering sustains the democratized-and-renewed state while occasionally starting a new emerging cycle. The expected policy therefore rides, then explains, then recycles, switching back when the cycle turns; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: action u[0..2], next state, previous state
C[3,type=float]         # Log-preference vector over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current belief: s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation: o[0]=novelty signal, o[1]=apex saturation, o[2]=democratization and renewal
u[1,type=int]           # Action: u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer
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

# State semantics: s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed.
# Observation semantics (rows of A and entries of C): o[0]=novelty signal, o[1]=apex saturation, o[2]=democratization and renewal.
# Action semantics (slices of B and entries of E): u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer.

# A[o, s] = P(o | s); rows are observations o[0..2], columns are hidden states s[0..2],
# and every column sums to 1. Cycle-position signals are noisy: a format at one position
# can look like its neighboring position on the timeline.
A={
  (0.76, 0.17, 0.07),
  (0.16, 0.72, 0.15),
  (0.08, 0.11, 0.78)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Riding (u0) grows an emerging format toward the apex and holds
# saturation; explaining and democratizing (u1) pushes the apex into renewed accessibility;
# recycling and pioneering (u2) sustains the democratized-and-renewed state and sometimes
# turns the cycle into a new emerging format. Off-cycle actions are mostly ineffective.
B={
  ( (0.40, 0.12, 0.10),
    (0.55, 0.82, 0.30),
    (0.05, 0.06, 0.60) ),
  ( (0.70, 0.03, 0.03),
    (0.25, 0.42, 0.45),
    (0.05, 0.55, 0.52) ),
  ( (0.72, 0.10, 0.17),
    (0.23, 0.72, 0.03),
    (0.05, 0.18, 0.80) )
}

# C: log-preferences over observations o[0..2]; ordering is novelty < apex saturation < democratization and renewal.
C={(-1.5, 0.1, 1.9)}

# D: prior over initial hidden states s[0..2]; most mass on the apex because 2027 is the predicted cycle apex.
D={(0.20, 0.60, 0.20)}

# E: habit prior over actions u[0..2]; leans toward riding the current format before explaining or recycling.
E={(0.40, 0.30, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=emerging, s[1]=apex, s[2]=democratized/renewed to
# o[0]=novelty, o[1]=apex saturation, o[2]=democratization and renewal, and B[u,s',s] =
# P(s_next | s_prev, u) for u[0]=ride, u[1]=explain/democratize, u[2]=recycle/pioneer.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) ∝ exp( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Pragmatic value (expected utility over cycle signals):
#   EU(u) = sum_o q(o | u) C[o], with C ordering o[2] > o[1] > o[0].
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16:
#   q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) / sum_v E[v] exp(gamma * neg-EFE(v)).
# Reading: EU pulls the operator toward democratization and renewal (s2, o2), while IG
# rewards actions that resolve whether a saturated format is still at its apex or has
# already turned; the selected policy should ride while s0 is believed, explain and
# democratize while s1 is believed, and recycle and pioneer while s2 is believed, with
# occasional cycle renewal returning belief to s0 and re-triggering riding.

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

Media-Cycle Position Tracker v2 - refined Active Inference GNN representation of a16z Big Ideas 2027 idea M44 (Elena Burger: "New media gets old (and that’s a good thing)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
