# GNN Model: Spiky-Specialist Team Assembly

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spiky-Specialist Team Assembly

## ModelAnnotation

This team-assembly model encodes the specialist-hiring thesis in "Why specialists will win in AI-native startups". An AI-native startup founder chooses whom to hire and how to support a spiky specialist while the team's true configuration is hidden: a consensus generalist team (s[0]), a spiky specialist hired alongside glaring weaknesses (s[1]), or an AI-leveraged specialist team (s[2]). Observations are consensus output (o[0]), a visible specialist edge (o[1]), or specialist-as-generalist outperformance (o[2]), with C = (-2.4, 0.3, 2.6) ranking broad specialist outperformance above a visible edge above consensus output. The actions are hire a consensus generalist (u[0]), hire a spiky specialist (u[1]), and equip the specialist with AI leverage (u[2]); consensus hiring is an illustrative incumbent-style foil that keeps or returns the team to consensus, spiky hiring moves a consensus team to a specialist hire and sustains an already leveraged team, and AI leverage converts a spiky hire into an AI-leveraged specialist team. The prior D = (0.58, 0.24, 0.18) starts mostly with a consensus team and little AI leverage, and the founder must infer configuration because a spiky hire still produces consensus-like output where its weaknesses show. The designed policy hires a spiky specialist when consensus output dominates, equips that hire with AI leverage when a specialist edge is visible, and hires further spiky specialists once the team is AI-leveraged; consensus hiring never attains a neg-EFE optimum among the 231 grid beliefs and is absent during seed 0. The assembly is illustrative, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=consensus output, o[1]=specialist edge visible, o[2]=specialist-as-generalist outperformance; cols s[0]=consensus generalist team, s[1]=spiky specialist hired, s[2]=AI-leveraged specialist team
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=hire consensus generalist (illustrative foil), u[1]=hire spiky specialist, u[2]=equip specialist with AI leverage; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=consensus output, o[1]=specialist edge visible, o[2]=specialist-as-generalist outperformance
D[3,1,type=float]       # Prior over hidden states s[0]=consensus generalist team, s[1]=spiky specialist hired, s[2]=AI-leveraged specialist team
E[3,type=float]         # Habit prior over actions u[0]=hire consensus generalist, u[1]=hire spiky specialist, u[2]=equip specialist with AI leverage
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=consensus output, o[1]=specialist edge visible, o[2]=outperformance
u[1,type=int]           # Chosen action index u[0]=consensus hire, u[1]=spiky specialist hire, u[2]=equip with AI leverage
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

# A: noisy likelihood P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=consensus generalist team, s[1]=spiky specialist hired,
# s[2]=AI-leveraged specialist team.
# Observations: o[0]=consensus output, o[1]=specialist edge visible,
# o[2]=specialist-as-generalist outperformance.
A={
  (0.78, 0.28, 0.06),
  (0.16, 0.56, 0.26),
  (0.06, 0.16, 0.68)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=hire a consensus generalist (deliberate illustrative foil): keeps
# a consensus team in place (s0->s0 = 0.82), dilutes a spiky hire back toward
# consensus (s1->s0 = 0.52), and dilutes an AI-leveraged team
# (s2->s0 = 0.40, s2->s1 = 0.44, s2->s2 = 0.16).
# Action u[1]=hire a spiky specialist: moves a consensus team to a specialist
# hire (s0->s1 = 0.62, s0->s0 = 0.22), is poor without AI support once a spiky
# hire exists (s1->s0 = 0.34, s1->s1 = 0.54, s1->s2 = 0.12), and sustains an
# AI-leveraged specialist team through further spiky hiring
# (s2->s2 = 0.58, s2->s1 = 0.32, s2->s0 = 0.10).
# Action u[2]=equip the specialist with AI leverage: has little effect on a
# consensus team (s0->s0 = 0.64), converts a spiky hire into an AI-leveraged
# team (s1->s2 = 0.62), and is less productive once the team is already
# leveraged (s2->s1 = 0.48, s2->s0 = 0.20, s2->s2 = 0.24).
B={
  ( (0.82, 0.52, 0.40),
    (0.12, 0.40, 0.44),
    (0.06, 0.08, 0.16) ),
  ( (0.22, 0.34, 0.10),
    (0.62, 0.54, 0.32),
    (0.16, 0.12, 0.58) ),
  ( (0.64, 0.12, 0.24),
    (0.22, 0.26, 0.52),
    (0.14, 0.62, 0.24) )
}

# C: log preferences favor specialist-as-generalist outperformance:
# o[0] consensus output < o[1] specialist edge visible < o[2] outperformance.
C={(-2.4, 0.3, 2.6)}

# D: start mostly with a consensus generalist team (0.58), with 0.24 a spiky
# hire and 0.18 AI-leveraged.
D={(0.58, 0.24, 0.18)}

# E: habit prior reflects incumbent-style consensus hiring and specialist hiring.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=consensus output, o[1]=specialist edge visible, o[2]=outperformance, for
# s[0]=consensus generalist team, s[1]=spiky specialist hired,
# s[2]=AI-leveraged specialist team.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.4, 0.3, 2.6) substituted:
#   EU(u) = -2.4 q(o0|u) + 0.3 q(o1|u) + 2.6 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.42, 0.34, 0.24):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[0]=consensus output and
# q(s)=(0.853, 0.127, 0.020):
#   u0 consensus hire: EU=-1.194, IG=0.152, neg-EFE=-1.043, q(pi)=~0.000
#   u1 spiky hire:     EU=-0.163, IG=0.198, neg-EFE= 0.035, q(pi)=0.999
#   u2 AI leverage:    EU=-0.619, IG=0.267, neg-EFE=-0.352, q(pi)=0.002
# Across a 21x21 belief-simplex grid, u0 consensus hire is neg-EFE-optimal on
# 0/231 points (IG-maximal on 1/231), u1 spiky hire on 135/231 (IG-maximal on
# 7/231), and u2 AI leverage on 96/231 (IG-maximal on 223/231, mean IG 0.273
# vs 0.231 for spiky hiring and 0.203 for consensus hiring). AI leverage is
# the broadest information probe; spiky hiring is pragmatic from consensus
# output and for sustaining an AI-leveraged team.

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

Spiky-Specialist Team Assembly v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M30 (Tom Hammer: "Why specialists will win in AI-native startups").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
