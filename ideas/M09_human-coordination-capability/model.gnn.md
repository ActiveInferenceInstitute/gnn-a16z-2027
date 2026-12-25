# GNN Model: Coordination-Aware Change Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A compact categorical Active Inference model of the coordination capability thesis in "Human coordination becomes a model capability", in which the decision maker is an enterprise change agent—a model pursuing a long-horizon reorganization or diffusion objective—choosing how to handle an organizational coordination bottleneck. Hidden state s[0] is coordination blocked, s[1] is human coordination in progress, and s[2] is coordination unlocked and diffusing; observations o[0] are stalled and misaligned, o[1] is responsive engagement, and o[2] is aligned adoption. Actions u[0] phone the human with authority who can change incentives, comp, or access, u[1] request access and set up meetings with stakeholders, and u[2] parallelize outreach as a tireless swarm across teams. The preference vector C = (-2.1, 0.1, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.58, 0.27, 0.15) starts mostly in the coordination-blocked state with residual uncertainty. Because the agent cannot directly observe whether stakeholders are actually aligned or merely responsive—only noisy signals of refusal, engagement, or adoption arrive—it must infer the coordination state. In these illustrative transitions calling the right human is pragmatically favored from s[0], negotiating access from s[1], and parallel swarm outreach from s[2], while drift out of s[2] represents attention fading or credit disputes reopening; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption
D[3,1,type=float]       # Prior over initial hidden states: s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked and diffusing
E[3,type=float]         # Habit prior over actions: u[0]=phone the human with authority, u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm
s[3,1,type=float]       # Current hidden-state belief over s[0]=blocked, s[1]=coordination in progress, s[2]=unlocked and diffusing
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=blocked, s'[1]=coordination in progress, s'[2]=unlocked and diffusing
o[3,1,type=int]         # Observation: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption
u[1,type=int]           # Chosen action index: u[0]=phone the human with authority, u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm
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
# o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption.
# A responsive meeting can look like progress without alignment, so s[1] and s[2]
# are the most confusable pair; stalled signals are comparatively distinct.
A={
  (0.78, 0.20, 0.06),
  (0.15, 0.62, 0.22),
  (0.07, 0.18, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked and diffusing.
# Action 0 = u[0] phone the human with authority: best s[0]->s[1] escalation (0.68 from s[0]),
#   partial progress from s[1], and disturbs diffusion from s[2] (0.38 to s[1]).
# Action 1 = u[1] request access and set up meetings: weaker from blocked s[0] (0.54 stays s[0]),
#   strongest s[1]->s[2] adoption path (0.60 from s[1]), and disturbs s[2].
# Action 2 = u[2] parallelize outreach as a swarm: stalls from blocked s[0] (0.60 stays s[0]),
#   substantial s[1]->s[2] progress (0.48), and strongest at sustaining diffusing s[2] (0.46).
B={
  ( (0.22, 0.24, 0.26),
    (0.68, 0.44, 0.38),
    (0.10, 0.32, 0.36) ),
  ( (0.54, 0.10, 0.22),
    (0.38, 0.30, 0.42),
    (0.08, 0.60, 0.36) ),
  ( (0.60, 0.16, 0.22),
    (0.34, 0.36, 0.32),
    (0.06, 0.48, 0.46) )
}

# C: log preferences that favor aligned adoption: o[0] < o[1] < o[2].
C={(-2.1, 0.1, 2.4)}

# D: start with most mass on coordination-blocked work while keeping uncertainty over engagement and diffusion.
D={(0.58, 0.27, 0.15)}

# E: habit prior slightly favors phoning a human and requesting access over launching a swarm.
E={(0.34, 0.38, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption,
# and s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked
# and diffusing; B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=phone the human with authority,
# u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0 | u) + 0.1 q(o1 | u) + 2.4 q(o2 | u),
#   which rewards actions whose predicted observations move toward o[2]=aligned adoption.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Worked t=0 prediction at D=(0.58, 0.27, 0.15) with E=(0.34, 0.38, 0.28):
#   u0: EU=+0.028, IG=0.247, neg-EFE=+0.275, q(pi=u0)=0.656
#   u1: EU=-0.090, IG=0.312, neg-EFE=+0.222, q(pi=u1)=0.313
#   u2: EU=-0.213, IG=0.309, neg-EFE=+0.096, q(pi=u2)=0.031
# Model-specific reading: at pure s[0] phoning the right human u[0] has the best EU (-0.11 vs -0.63
# and -0.75); at s[1] access requests and meetings u[1] have the best EU (+0.85 vs +0.57 for u[2])
# even though u[2] has higher IG there (0.27 vs 0.23); at s[2] parallel swarm u[2] has the best EU
# (+0.45). Over the 21x21 belief simplex u[2] is IG-maximal on most grid beliefs (164/231, mean IG
# 0.270/0.295/0.304 for u0/u1/u2), so parallel outreach carries the widest predicted-state spread
# while the early human-call choice is pragmatic, not information-maximizing.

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

Coordination-Aware Change Agent v3 (remediated Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M09 (Anish Acharya, Apps: "Human coordination becomes a model capability").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
