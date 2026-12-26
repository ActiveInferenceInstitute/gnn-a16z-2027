# GNN Model: Spiky-Specialist Team Assembly

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spiky-Specialist Team Assembly

## ModelAnnotation

This team-assembly model encodes the specialist-hiring thesis in "Why specialists will win in AI-native startups". An AI-native startup founder chooses whom to hire and how to support a spiky specialist while the team's true configuration is hidden: a consensus generalist team (s[0]), a spiky specialist hired alongside glaring weaknesses (s[1]), or an AI-leveraged specialist team (s[2]). Observations are consensus output (o[0]), a visible specialist edge (o[1]), and specialist-as-generalist outperformance (o[2]); a fluent consensus answer can look like a specialist edge, a spiky hire's uncovered weaknesses make its output look consensus-like, and a rare spike hit can mimic broad outperformance. With C = (-2.2, 0.6, 2.8), broad specialist outperformance above a visible edge above consensus output, the actions are hire a consensus generalist (u[0]), hire a spiky specialist (u[1]), and equip the specialist with AI leverage (u[2]); spiky hiring moves a consensus team toward an unmanaged spike, AI leverage converts a spiky hire into an AI-leveraged team but can mislead or homogenize if over-applied, consensus hiring dilutes a specialist team yet can consolidate breadth once AI leverage is in place, and further spiky hires sustain an AI-leveraged team. The prior D = (0.56, 0.25, 0.19) starts mostly with a consensus team and little AI leverage, and the habit prior E = (0.48, 0.32, 0.20) reflects incumbent-style consensus hiring; the assembly is illustrative, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=consensus output, o[1]=specialist edge visible, o[2]=specialist-as-generalist outperformance; cols s[0]=consensus generalist team, s[1]=spiky specialist hired, s[2]=AI-leveraged specialist team
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=hire consensus generalist, u[1]=hire spiky specialist, u[2]=equip specialist with AI leverage; rows s'[0..2], cols s[0..2]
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

# A: asymmetric P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=consensus generalist team, s[1]=spiky specialist hired,
# s[2]=AI-leveraged specialist team.
# Observations: o[0]=consensus output, o[1]=specialist edge visible,
# o[2]=specialist-as-generalist outperformance.
# Confusions: a consensus team can produce a fluent answer that looks like a
# specialist edge (o[1]|s0 = 0.30); a spiky hire whose weaknesses show can look
# consensus-grade (o[0]|s1 = 0.34) and a rare spike hit can look like broad
# outperformance (o[2]|s1 = 0.12); an AI-leveraged team can still show visible
# edge without full breadth (o[1]|s2 = 0.16).
A={
  (0.64, 0.34, 0.03),
  (0.30, 0.54, 0.16),
  (0.06, 0.12, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=hire a consensus generalist: keeps a consensus team in place
# (s0->s0 = 0.80, s0->s1 = 0.14); dilutes a spiky hire toward consensus
# (s1->s0 = 0.44, s1->s1 = 0.40, s1->s2 = 0.16); once a specialist team is
# AI-leveraged, a complementary generalist operator absorbs routine breadth and
# sustains it (s2->s2 = 0.62, s2->s1 = 0.26, s2->s0 = 0.12).
# Action u[1]=hire a spiky specialist: moves a consensus team to an unmanaged
# spike (s0->s1 = 0.68, s0->s0 = 0.20, s0->s2 = 0.12); stacking more spikes
# without AI support multiplies weaknesses and coordination cost
# (s1->s0 = 0.26, s1->s1 = 0.62, s1->s2 = 0.12); further spiky hires sustain an
# AI-leveraged team (s2->s2 = 0.42, s2->s1 = 0.42, s2->s0 = 0.16).
# Action u[2]=equip the specialist with AI leverage: has little effect without a
# specialist and can homogenize a consensus team (s0->s0 = 0.70, s0->s1 = 0.14,
# s0->s2 = 0.16); converts a spiky hire into an AI-leveraged team
# (s1->s2 = 0.62, s1->s1 = 0.24, s1->s0 = 0.14, with Gell-Mann-amnesia failures
# sending the specialist astray); re-equipping an already leveraged team has
# diminishing returns (s2->s2 = 0.36, s2->s1 = 0.46, s2->s0 = 0.18).
B={
  ( (0.80, 0.44, 0.12),
    (0.14, 0.40, 0.26),
    (0.06, 0.16, 0.62) ),
  ( (0.20, 0.26, 0.16),
    (0.68, 0.62, 0.42),
    (0.12, 0.12, 0.42) ),
  ( (0.70, 0.14, 0.18),
    (0.14, 0.24, 0.46),
    (0.16, 0.62, 0.36) )
}

# C: log preferences favor specialist-as-generalist outperformance:
# o[0] consensus output < o[1] specialist edge visible < o[2] outperformance.
C={(-2.2, 0.6, 2.8)}

# D: start mostly with a consensus generalist team (0.56), with 0.25 a spiky
# hire and 0.19 AI-leveraged.
D={(0.56, 0.25, 0.19)}

# E: habit prior reflects incumbent-style consensus hiring and specialist
# hiring with some AI-leverage habit.
E={(0.48, 0.32, 0.20)}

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
# Pragmatic value with C = (-2.2, 0.6, 2.8) substituted:
#   EU(u) = -2.2 q(o0|u) + 0.6 q(o1|u) + 2.8 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.48, 0.32, 0.20):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: spiky hiring creates an unmanaged spike from a consensus team but
# stacking spikes without AI support multiplies weaknesses; AI leverage is the
# conversion move from unmanaged spike to AI-leveraged team; consensus hiring
# dilutes a spike yet consolidates an already leveraged specialist team.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M30.json
# and the manuscript table.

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

Spiky-Specialist Team Assembly v1.3 (v4 model redesign) - GNN representation of a16z Big Ideas 2027 idea M30 (Tom Hammer: "Why specialists will win in AI-native startups").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
