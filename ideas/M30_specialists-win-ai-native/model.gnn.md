# GNN Model: Spiky-Specialist Team Assembly

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spiky-Specialist Team Assembly

## ModelAnnotation

A compact categorical Active Inference model of the specialist-hiring thesis in "Why specialists will win in AI-native startups". The decision maker is an AI-native startup founder deciding whom to hire and how to support a spiky specialist with AI leverage. Hidden state s tracks team configuration: a consensus generalist team (s[0]), a spiky specialist hired (s[1]), and an AI-leveraged specialist team (s[2]). Observations o are noisy readouts of team output: consensus output (o[0]), a visible specialist edge (o[1]), and specialist-as-generalist outperformance (o[2]). Actions u are hire a consensus generalist (u[0]), hire a spiky specialist (u[1]), and equip the specialist with AI leverage (u[2]). The preference vector C ranks specialist-as-generalist outperformance above a visible specialist edge above consensus output (o[0] < o[1] < o[2]), and the prior D starts mostly in a consensus generalist team before founders deliberately hire spiky specialists. Inference is required because consensus-sounding output, a visible spike, and broad outperformance are noisy indicators of the team's real configuration. The designed adaptive policy hires a spiky specialist when the team looks like consensus generalists, equips a new specialist with AI leverage when only a spike is visible, and keeps hiring spiky specialists to sustain an AI-leveraged team while re-equipping leverage whenever a new hire lacks support. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action, next state, previous state
C[3,type=float]         # Log-preference over o[0]=consensus output, o[1]=specialist edge visible, o[2]=specialist-as-generalist outperformance
D[3,1,type=float]       # Prior over s[0]=consensus generalist team, s[1]=spiky specialist hired, s[2]=AI-leveraged specialist team
E[3,type=float]         # Habit prior over u[0]=hire consensus generalist, u[1]=hire spiky specialist, u[2]=equip specialist with AI leverage
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0..2]
u[1,type=int]           # Chosen action index u[0..2]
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

# A: noisy readout of team output; columns are P(o|s) and sum to 1.
# Hidden states: s[0]=consensus generalist team, s[1]=spiky specialist hired,
# s[2]=AI-leveraged specialist team.
# Observations: o[0]=consensus output, o[1]=specialist edge visible,
# o[2]=specialist-as-generalist outperformance.
A={
  (0.76, 0.10, 0.08),
  (0.16, 0.68, 0.16),
  (0.08, 0.22, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=hire a consensus generalist: keeps or returns the team to a
# consensus configuration and dilutes specialist edge.
# Action u[1]=hire a spiky specialist: moves a consensus team toward a spiky
# specialist hire and, in an AI-leveraged team, further spiky hiring sustains
# outperformance while new hires without leverage drift to the specialist-only state.
# Action u[2]=equip the specialist with AI leverage: converts a spiky hire into an
# AI-leveraged specialist team; late leverage support on an already leveraged team
# is less productive than hiring the next specialist.
B={
  ( (0.80, 0.34, 0.42),
    (0.12, 0.56, 0.38),
    (0.08, 0.10, 0.20) ),
  ( (0.12, 0.16, 0.05),
    (0.80, 0.62, 0.30),
    (0.08, 0.22, 0.65) ),
  ( (0.48, 0.05, 0.06),
    (0.38, 0.13, 0.40),
    (0.14, 0.82, 0.54) )
}

# C: log preferences favor specialist-as-generalist outperformance: o[0]=consensus
# output < o[1]=specialist edge visible < o[2]=specialist-as-generalist outperformance.
C={(-2.4, 0.3, 2.6)}

# D: start mostly with a consensus generalist team and little AI leverage.
D={(0.58, 0.26, 0.16)}

# E: habit prior reflects incumbent-style consensus hiring and specialist hiring.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=consensus output, o[1]=specialist edge visible,
# o[2]=specialist-as-generalist outperformance, and s[0]=consensus generalist team,
# s[1]=spiky specialist hired, s[2]=AI-leveraged specialist team.
# Prediction: q(s') = B[u] q(s) for u in {hire consensus generalist, hire spiky
# specialist, equip specialist with AI leverage}; q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of observed team output):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about team configuration s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Hiring a spiky specialist is pragmatic in the
# consensus state, AI leverage is pragmatic in the specialist-hired state, and
# further spiky hiring sustains the AI-leveraged team; IG rewards actions that reveal
# whether output is consensus, a visible spike, or genuine specialist breadth.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16
gamma: 16.0

## Footer

Spiky-Specialist Team Assembly v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M30 (Tom Hammer: "Why specialists will win in AI-native startups").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
