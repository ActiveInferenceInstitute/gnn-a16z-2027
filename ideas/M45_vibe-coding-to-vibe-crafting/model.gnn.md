# GNN Model: Taste-Details Craft Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Taste-Details Craft Loop

## ModelAnnotation

A compact categorical Active Inference model of the shift from vibe-coding to vibe-crafting in "We move from vibe-coding to vibe-crafting". The decision maker is an AI-assisted maker choosing among accepting and shipping the current draft (u0), pushing the model out of its default register (u1), and carving and finishing details (u2). Hidden states track the draft's unobserved position in the craft loop: default AI output (s0), details in progress (s1), and crafted work (s2), inferred from noisy slop (o0), iteration (o1), and finished-craft (o2) signals. C = (-1.8, -0.1, 1.9) prefers finished craft over iteration over slop, and D = (0.70, 0.20, 0.10) starts mostly in the default output register. The transition tensor is stage-matched: pushing from default output moves the draft into details in progress and spreads it across craft stages when belief is uncertain, carving converts details into crafted work (or degrades crafted work if over-carved), and accepting and shipping sustains crafted work while often starting the next default draft. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 4/5/3, trace u1,u1,u2,u0,u0,u1,u1,u2,u0,u0,u1,u2), opening with pushes from the prior default register and switching between carving, shipping, and pushing as observations change the inferred craft stage; the rollout is distinct from the voice-to-writing model's trace. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2]=(slop, iteration, finished craft), columns s[0..2]=(default, in progress, crafted)
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]: u[0]=accept and ship, u[1]=push out of default, u[2]=carve details
C[3,type=float]         # Log-preference over observations o[0..2]: (-1.8, -0.1, 1.9)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: (0.70, 0.20, 0.10)
E[3,type=float]         # Habit prior over actions u[0..2]: (0.42, 0.32, 0.26)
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
# and every column sums to 1. Default output emits slop o0 with 0.76; in-progress details are
# the most ambiguous state (o1 0.64, with leaks to slop 0.17 and finished craft 0.25), and
# crafted work emits the preferred finished-craft signal o2 with 0.71.
A={
  (0.76, 0.14, 0.04),
  (0.17, 0.64, 0.25),
  (0.07, 0.22, 0.71)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Action slices encode the craft loop's levers:
#   u0 accept and ship current draft: from s0 locks in default output (s0 0.84); from s1 ships
#      a half-finished draft (s1 0.50, s2 0.20, s0 0.30); from s2 sustains crafted work 0.74
#      and often starts the next default draft s0 0.20 (s1 0.06).
#   u1 push model out of default: from s0 moves to details in progress s1 0.58 (stays s0 0.30,
#      s2 0.12); from s1 spreads across s1 0.48, s2 0.36, s0 0.16; from s2 over-pushes and
#      regresses toward details s1 0.46 (s2 0.40, s0 0.14).
#   u2 carve and finish details: from s0 is ineffective without a push (stays s0 0.74); from s1
#      finishes the draft into crafted work s2 0.64 (s1 0.30, s0 0.06); from s2 over-carving
#      degrades the work (s1 0.42, s2 0.50, s0 0.08).
B={
  ( (0.84, 0.30, 0.20),
    (0.10, 0.50, 0.06),
    (0.06, 0.20, 0.74) ),
  ( (0.30, 0.16, 0.14),
    (0.58, 0.48, 0.46),
    (0.12, 0.36, 0.40) ),
  ( (0.74, 0.06, 0.08),
    (0.18, 0.30, 0.42),
    (0.08, 0.64, 0.50) )
}

# C: log-preferences over observations o[0..2]; ordering is slop < iteration < finished craft.
C={(-1.8, -0.1, 1.9)}

# D: prior over initial hidden states s[0..2]; starts mostly in the model's default output register.
D={(0.70, 0.20, 0.10)}

# E: habit prior over actions u[0..2]; leans toward accepting the model's default output.
E={(0.42, 0.32, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=default output, s[1]=details in progress, s[2]=crafted work
# to o[0]=slop, o[1]=iteration, o[2]=finished craft, and B[u,s',s] = P(s_next | s_prev, u)
# for u[0]=accept and ship, u[1]=push out of default, u[2]=carve and finish details.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,
# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t
# and ⊙ is elementwise multiplication with the predicted next-state belief.
# Pragmatic value (expected utility over craft signals), substituting C=(-1.8, -0.1, 1.9):
#   EU(u) = sum_o q(o | u) C[o] = -1.8 q(o0|u) - 0.1 q(o1|u) + 1.9 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16 and E=(0.42, 0.32, 0.26):
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).
# Worked evaluation at the prior D=(0.70, 0.20, 0.10) (before the first sampled observation):
#   u0 ship:      EU=-0.623, IG=0.271, neg-EFE=-0.353, q(pi=u0)<0.001
#   u1 push:      EU=-0.019, IG=0.264, neg-EFE=0.244,  q(pi=u1)=0.991
#   u2 carve:     EU=-0.357, IG=0.321, neg-EFE=-0.036, q(pi=u2)=0.009
# At pure hidden states the neg-EFE argmax is stage-matched: u1 at s0 (0.08 vs -0.60/-0.81),
# u2 at s1 (0.94 vs 0.21/0.56), and u0 at s2 (0.95 vs 0.62/0.78).
# Reading: the policy is primarily pragmatic. Pushing out of default is EU-best at s0 and at the
# prior D (q(pi=u1)=0.991), but it is not the global information-gain maximizer: on the 21x21
# simplex grid u0 is IG-maximal at 153 points, u2 at 74, and u1 at only 4 (mean IG 0.26 for u1
# versus 0.29 for u2 and 0.31 for u0); u1 is IG-maximal at pure s0, where pushing has spread in
# its outcome. Information gain is a modest secondary term that helps separate ambiguous craft
# stages; the push-first pattern comes from EU moving a default draft toward iteration.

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

Taste-Details Craft Loop v3 - remediated Active Inference GNN representation of a16z Big Ideas 2027 idea M45 (Robert Hackett: "We move from vibe-coding to vibe-crafting").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
