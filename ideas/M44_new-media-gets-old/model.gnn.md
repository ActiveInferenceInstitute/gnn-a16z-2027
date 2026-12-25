# GNN Model: Media-Cycle Position Tracker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Media-Cycle Position Tracker

## ModelAnnotation

A compact categorical Active Inference model of the media-cycle thesis in "New media gets old (and that's a good thing)". The essay is a prediction about media cycles and names no individual actor, so the decision maker is an illustrative media creator or programming lead standing in for the creators the essay describes, choosing how to position a format: ride the current format (u0), explain and democratize it (u1), or recycle and pioneer (u2). Hidden states track the unobserved cycle position — emerging format (s0), cycle apex (s1), and democratized and renewed (s2) — inferred from noisy novelty (o0), apex-saturation (o1), and democratization-and-renewal (o2) signals. C = (-1.6, -1.2, 2.8) strongly prefers democratized renewal over apex saturation and scarcity, while D = (0.16, 0.74, 0.10) concentrates on the apex because the essay predicts 2027 is the apex of the current new-media cycle. The stage-matched transition tensor makes riding grow an emerging format toward the apex, explaining and democratizing convert apex saturation into renewed accessibility, and recycling and pioneering sustain renewal while sometimes seeding a new emerging cycle; observations lag the cycle and are noisy, so the operator must infer whether the turn has already happened. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 1/8/3), opening with explain-and-democratize from the apex prior, switching to recycle-and-pioneer when renewal signals dominate, briefly riding after a cycle turn, and returning to explaining; preference gain stays comfortably positive across seeds 0-4. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2]=(novelty, apex saturation, renewal), columns s[0..2]=(emerging, apex, renewed)
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]: u[0]=ride, u[1]=explain/democratize, u[2]=recycle/pioneer
C[3,type=float]         # Log-preference over observations o[0..2]: (-1.6, -1.2, 2.8)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: (0.16, 0.74, 0.10)
E[3,type=float]         # Habit prior over actions u[0..2]: (0.36, 0.34, 0.30)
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
# and every column sums to 1. Apex saturation is the easiest cycle position to recognize
# (o1 emitted from s1 with 0.86), novelty and renewal are noisier neighbors, and a renewed
# format emits the preferred renewal signal o2 with 0.80.
A={
  (0.74, 0.08, 0.06),
  (0.18, 0.86, 0.14),
  (0.08, 0.06, 0.80)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Action slices encode the cycle's levers:
#   u0 ride current format: from s0 grows toward apex s1 with 0.72 (stays s0 0.20); from s1
#      holds apex saturation (s1 0.82, s2 0.12); from s2 regresses toward saturation (s1 0.40,
#      stays s2 0.54).
#   u1 explain and democratize: from s0 stays emerging 0.68 (s1 0.24); from s1 converts to
#      renewed accessibility s2 with 0.70 (s1 0.25); from s2 pushes back toward saturation
#      (s1 0.54, s2 0.40) as further explainers make the format feel old.
#   u2 recycle and pioneer: from s0 stays emerging 0.78 (s1 0.16); from s1 holds saturation
#      0.48 while reviving/seeding renewal s2 0.30 and new s0 0.22; from s2 sustains renewal
#      0.66 and often starts a new emerging cycle s0 0.22 (s1 0.12).
B={
  ( (0.20, 0.06, 0.06),
    (0.72, 0.82, 0.40),
    (0.08, 0.12, 0.54) ),
  ( (0.68, 0.05, 0.06),
    (0.24, 0.25, 0.54),
    (0.08, 0.70, 0.40) ),
  ( (0.78, 0.22, 0.22),
    (0.16, 0.48, 0.12),
    (0.06, 0.30, 0.66) )
}

# C: log-preferences over observations o[0..2]; ordering is novelty < apex saturation < democratization and renewal.
C={(-1.6, -1.2, 2.8)}

# D: prior over initial hidden states s[0..2]; strongly on the apex because 2027 is the predicted cycle apex.
D={(0.16, 0.74, 0.10)}

# E: habit prior over actions u[0..2]; slightly favors riding before explaining or recycling.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=emerging, s[1]=apex, s[2]=democratized/renewed to
# o[0]=novelty, o[1]=apex saturation, o[2]=democratization and renewal, and B[u,s',s] =
# P(s_next | s_prev, u) for u[0]=ride, u[1]=explain/democratize, u[2]=recycle/pioneer.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,
# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t
# and ⊙ is elementwise multiplication with the predicted next-state belief.
# Pragmatic value (expected utility over cycle signals), substituting C=(-1.6, -1.2, 2.8):
#   EU(u) = sum_o q(o | u) C[o] = -1.6 q(o0|u) - 1.2 q(o1|u) + 2.8 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16 and E=(0.36, 0.34, 0.30):
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).
# Worked evaluation at the prior D=(0.16, 0.74, 0.10) (before the first sampled observation):
#   u0 ride:       EU=-0.545, IG=0.289, neg-EFE=-0.256, q(pi=u0)<0.001
#   u1 explain:    EU=0.674,  IG=0.413, neg-EFE=1.087,  q(pi=u1)>0.999
#   u2 recycle:    EU=-0.166, IG=0.467, neg-EFE=0.301,  q(pi=u2)<0.001
# At pure hidden states the neg-EFE argmax matches the cycle stage: u0 at s0 (-0.49 vs -0.58/-0.72),
# u1 at s1 (1.39 vs -0.41/0.31), and u2 at s2 (1.29 vs 0.98/0.57).
# Reading: EU dominates the policy because renewal is strongly preferred; IG reinforces u1 on most
# mixed beliefs (IG-maximal on 136 of 231 simplex-grid points, u2 on 95, and u0 on none; mean IG
# 0.43 for u1 and u2 versus 0.35 for u0). The ride action u0 is still EU-optimal near pure s0 and
# is exercised during the seed-0 cycle turn; explaining is not an exploration detour but the
# pragmatic move at the apex, while information gain keeps renewal-side beliefs distinguishable.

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

Media-Cycle Position Tracker v3 - remediated Active Inference GNN representation of a16z Big Ideas 2027 idea M44 (Elena Burger: "New media gets old (and that’s a good thing)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
