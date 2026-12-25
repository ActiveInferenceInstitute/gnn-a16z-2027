# GNN Model: Lab-to-Media Distribution Funnel

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Lab-to-Media Distribution Funnel

## ModelAnnotation

A compact categorical Active Inference model of the research-media-as-access proposal in "Research media as access". The decision maker is an illustrative research-media editor or platform lead at an a16z-style media arm choosing how to give a lab a distribution platform: pitch the lab directly (u0), extend the originals format (u1), or collaborate with MTS (u2). Hidden states s[0..2] record the lab's unobserved funnel stage — unmediated research (s0), access in progress (s1), or distribution access realized (s2) — inferred from noisy demand signals o0 weak demand, o1 early engagement, and o2 strong demand proof. C = (-2.0, 0.2, 1.8) ranks strong proof above early engagement above weak demand, while D = (0.62, 0.24, 0.14) starts with most mass on unmediated research. The transition tensor is stage-matched and asymmetric: pitching moves s0 toward s1, originals packaging converts s1 to s2, and MTS collaboration sustains s2 with occasional drift back to s1; because the stage is not directly observed, the editor must infer when to switch moves from noisy signals rather than follow a fixed funnel script. On the seed-0 rollout the policy exercises all three actions (counts u0/u1/u2 = 2/6/4), choosing originals packaging initially because the early-engagement signal puts mass on s1 and falling back to direct pitching when ambiguous weak-demand signals pull belief back toward s0; belief entropy is not monotonically reduced on every seed because noisy demand readouts and drift can widen the posterior late in a run. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2]=(weak, early, strong demand), columns s[0..2]=(unmediated, in progress, realized)
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]: u[0]=pitch labs, u[1]=extend originals, u[2]=collaborate with MTS
C[3,type=float]         # Log-preference over observations o[0..2]: (-2.0, 0.2, 1.8)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: (0.62, 0.24, 0.14)
E[3,type=float]         # Habit prior over actions u[0..2]: (0.32, 0.38, 0.30)
s[3,1,type=float]       # Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof
u[1,type=int]           # Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS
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

# State semantics: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized.
# Observation semantics (rows of A and entries of C): o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof.
# Action semantics (slices of B and entries of E): u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS.

# A[o, s] = P(o | s); rows are observations o[0..2], columns are hidden states s[0..2],
# and every column sums to 1. Strong demand proof is the cleanest signal (emitted by s2 with
# 0.81), while an in-progress lab leaks into both weak and strong signals and unmediated labs
# can show early engagement with probability 0.14.
A={
  (0.78, 0.14, 0.05),
  (0.16, 0.72, 0.14),
  (0.06, 0.14, 0.81)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Action slices encode the funnel's editorial levers:
#   u0 pitch labs directly: from s0 moves to s1 with 0.60 (stays s0 0.34, reaches s2 0.06);
#      from s1 holds s1 0.74 (s2 0.18); from s2 sustains s2 0.60 but drifts back to s1 0.32.
#   u1 extend originals format: from s0 mostly stays s0 0.56 (s1 0.38); from s1 converts to
#      realized access s2 with 0.62 (s1 0.31); from s2 sustains s2 0.77 (drifts to s1 0.18).
#   u2 collaborate with MTS: from s0 is largely ineffective (stays s0 0.78, s1 0.16); from
#      s1 is slower than originals packaging (s2 0.40, stays s1 0.48); from s2 best sustains
#      realized distribution access (s2 0.86, drifts to s1 0.10).
B={
  ( (0.34, 0.08, 0.08),
    (0.60, 0.74, 0.32),
    (0.06, 0.18, 0.60) ),
  ( (0.56, 0.07, 0.05),
    (0.38, 0.31, 0.18),
    (0.06, 0.62, 0.77) ),
  ( (0.78, 0.12, 0.04),
    (0.16, 0.48, 0.10),
    (0.06, 0.40, 0.86) )
}

# C: log-preferences over observations o[0..2]; ordering is weak demand < early engagement < strong proof.
C={(-2.0, 0.2, 1.8)}

# D: prior over initial hidden states s[0..2]; most mass on unmediated research that needs a platform.
D={(0.62, 0.24, 0.14)}

# E: mild habit prior over actions u[0..2]; slightly favors originals packaging before direct pitches or MTS.
E={(0.32, 0.38, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=unmediated, s[1]=in progress, s[2]=realized access to
# o[0]=weak demand, o[1]=early engagement, o[2]=strong proof, and B[u,s',s] = P(s_next | s_prev, u)
# for u[0]=direct pitch, u[1]=originals extension, u[2]=MTS collaboration.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,
# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t
# and ⊙ is elementwise multiplication with the predicted next-state belief.
# Pragmatic value (expected utility over demand observations), substituting C=(-2.0, 0.2, 1.8):
#   EU(u) = sum_o q(o | u) C[o] = -2.0 q(o0|u) + 0.2 q(o1|u) + 1.8 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16 and E=(0.32, 0.38, 0.30):
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).
# Worked evaluation at the prior D=(0.62, 0.24, 0.14) (before the first sampled observation):
#   u0 pitch:      EU=-0.046, IG=0.320, neg-EFE=0.275, q(pi=u0)=0.244
#   u1 originals:  EU=-0.081, IG=0.415, neg-EFE=0.334, q(pi=u1)=0.750
#   u2 MTS:        EU=-0.358, IG=0.399, neg-EFE=0.042, q(pi=u2)=0.006
# At pure hidden states the neg-EFE argmax is stage-matched: u0 at s0 (-0.06 vs -0.38/-0.79),
# u1 at s1 (1.09 vs 0.45/0.79), and u2 at s2 (1.31 vs 1.07/1.24).
# Reading: EU drives the stage-matched funnel moves, while IG is a modest secondary term (mean IG
# around 0.32-0.37 nats across the belief simplex; u2 is IG-maximal on 128 of 231 grid beliefs,
# u1 on 68, u0 on 35, and at the prior D u1's IG 0.415 slightly exceeds u0's 0.320). Direct
# pitching from s0 is chosen for its pragmatic gain despite lower IG, so the model is primarily
# pragmatic with information-based tie-breaking; on seed 0 it pitches u0 twice, packages u1 six
# times, and collaborates u2 four times as demand signals move belief between s0, s1, and s2.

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

Lab-to-Media Distribution Funnel v3 - remediated Active Inference GNN representation of a16z Big Ideas 2027 idea M43 (Steven Xiao: "Research media as access").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
