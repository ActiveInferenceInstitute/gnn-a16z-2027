# GNN Model: Experience-Seeking Consumer Choice

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Experience-Seeking Consumer Choice

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the experiencemaxxing thesis in “Experiencemaxxing”, where a consumer allocates a session among efficient utility work (u0), a solo AI-generated experience (u1), and inviting friends to co-create a shared AI experience (u2). Hidden state s is the depth of the current experience: a shallow single-player or utilitarian session (s0), a responsive solo experience that adapts and remembers (s1), or a shared immersive experience in which friends co-create and persist (s2). Observations o are noisy readouts of a flat or utilitarian outcome (o0), an engaging adaptive experience (o1), and a shared story worth remembering (o2), with novelty sheen making shallow sessions look adaptive (A[o1|s0]=0.28) and bad solo sessions feeling flat (A[o0|s1]=0.26). Log-preferences C=(-1.4, 1.0, 2.2) value shared stories most and flat utility least, D=(0.68, 0.22, 0.10) starts mostly shallow while allowing early glimpses, and E=(0.54, 0.31, 0.15) leans toward utility and solo habits. Solo engagement lifts shallow sessions and sustains shared ones as a responsive solo fallback, inviting friends converts responsive solo play into shared co-creation but repeated inviting without engagement lapses, and utility keeps or drags sessions shallow; this is illustrative, not an empirical forecast of entertainment demand.

## StateSpaceBlock

# Hidden states s: s[0]=shallow single-player state, s[1]=responsive solo experience, s[2]=shared immersive experience
# Observations o: o[0]=flat or utilitarian outcome, o[1]=engaging adaptive experience, o[2]=shared story worth remembering
# Actions u: u[0]=use efficient utility, u[1]=engage solo AI experience, u[2]=invite friends to co-create
A[3,3,type=float]      # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]    # Transition tensor B[u, s', s]: action u[0..2], next state s'[0..2], previous state s[0..2]
C[3,type=float]        # Log-preference vector over observations o[0..2]
D[3,1,type=float]      # Prior over initial hidden states s[0..2]
E[3,type=float]        # Habit prior over actions u[0..2]
s[3,1,type=float]      # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]        # Observation index over o[0..2]
u[1,type=int]          # Chosen action index over u[0..2]
π[3,type=float]        # Policy over the three actions u[0..2]
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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

# A: P(o | s); rows o0/o1/o2, columns s0/s1/s2; every column sums to 1. A shallow
# single-player or utilitarian session (s0) reads as flat (0.63) but novelty sheen can
# mimic an engaging adaptive experience (0.28) and rarely a shared story (0.09). A
# responsive solo experience (s1) reads as engaging adaptive (0.62), with bad sessions
# feeling flat (0.26) and parasocial presence looking shared (0.12). A shared immersive
# experience (s2) reads as a shared story (0.70), with group sessions still reading as
# adaptive solo play (0.28) or rarely flat (0.02).
A={
  (0.63, 0.26, 0.02),
  (0.28, 0.62, 0.28),
  (0.09, 0.12, 0.70)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 use efficient utility: keeps shallow s0 shallow (0.86) and drags responsive or shared
# sessions back toward shallow/utilitarian use (0.52 s0 from s1; 0.36 s0 and 0.46 s1 from s2).
# u1 engage solo AI experience: lifts shallow s0 into responsive solo (0.56 to s1, 0.12 to
# s2), consolidates responsive s1 (0.66 s1, 0.22 s2), and sustains a shared session as a
# responsive solo fallback when friends lapse (0.56 to s1, 0.34 s2, 0.10 s0 from s2).
# u2 invite friends to co-create: premature from shallow s0 (0.50 stays s0, 0.42 s1, 0.08 s2),
# converts responsive solo s1 into shared co-creation (0.72 to s2, 0.23 s1, 0.05 s0), and repeated
# inviting without solo engagement lapses shared sessions (0.56 to s1, 0.24 s2, 0.20 s0 from s2).
B={
  ( (0.86, 0.52, 0.36),
    (0.10, 0.38, 0.46),
    (0.04, 0.10, 0.18) ),
  ( (0.32, 0.12, 0.10),
    (0.56, 0.66, 0.56),
    (0.12, 0.22, 0.34) ),
  ( (0.50, 0.05, 0.20),
    (0.42, 0.23, 0.56),
    (0.08, 0.72, 0.24) )
}

# C: log preferences; flat/utilitarian outcome penalized mildly, adaptive solo experience valued, shared story best.
C={(-1.40, 1.00, 2.20)}

# D: starts mostly shallow single-player/utilitarian with meaningful uncertainty about responsive or shared depth.
D={(0.68, 0.22, 0.10)}

# E: habit prior leans toward utility and solo use after the outcomemaxxing phase.
E={(0.54, 0.31, 0.15)}

## Equations

# Generative model for Experience-Seeking Consumer Choice:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.40 q(o0 | u) +1.00 q(o1 | u) +2.20 q(o2 | u), with C = (-1.40, 1.00, 2.20).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.54, 0.31, 0.15).
#
# Efficient utility (u0) is the incumbent habit: it keeps shallow sessions shallow (0.86 s0)
# and drags responsive or shared sessions back toward shallow/utilitarian use. Solo engagement
# (u1) lifts shallow s0 into responsive solo play (0.56 to s1, 0.12 to s2), consolidates s1
# (0.66 s1, 0.22 s2), and sustains a shared session as a responsive solo fallback when friends
# lapse (0.56 s1, 0.34 s2 from s2). Inviting friends (u2) converts responsive solo s1 into
# shared co-creation (0.72 to s2, 0.23 s1, 0.05 s0), is premature from shallow s0 (0.50 s0), and lapses shared
# sessions under repeated inviting without solo engagement (0.56 to s1, 0.24 s2 from s2).
# Novelty sheen makes shallow sessions look adaptive (A[o1|s0]=0.28) and shared sessions
# rarely feel flat (A[o0|s2]=0.02), so experience depth must be inferred from noisy readouts.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M37.json and the manuscript worked-example table; they
# are not hand-copied here.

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

## Footer

Experience-Seeking Consumer Choice v4 - GNN representation of a16z Big Ideas 2027 idea M37 (Alex Immerman: "Experiencemaxxing").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
