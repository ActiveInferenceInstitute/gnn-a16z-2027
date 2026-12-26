# GNN Model: Traction-First Seed Screen

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Traction-First Seed Screen

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the traction-first screening thesis in “Revenue is the new pre-seed”, where a seed investor’s screening agent chooses how to evaluate a company at the first screen. Hidden state s is the basis of the screening relationship: an unverified proxy match built on name, school, last employer, or warm introduction (s0), verified traction measured from billing, bank, cap table, and product usage (s1), or a traction-backed commitment to a meeting or early check (s2). Observations o are noisy readouts of proxy signals only (o0), verified traction numbers (o1), and a traction-backed meeting or check (o2), with proxy matches frequently emitting pseudo-traction readouts (A[o1|s0]=0.35) while verified traction reads sharply (A[o1|s1]=0.84) and commitments can still carry proxy chatter (A[o0|s2]=0.18). Actions u are screening on proxies (u0, the legacy habit), verifying traction numbers (u1), and committing to a meeting or early check (u2); C=(-2.2, 0.2, 2.8) ranks o0 < o1 < o2 with most value on a traction-backed commitment, D=(0.79, 0.14, 0.07) starts mostly proxy-based, and E=(0.67, 0.23, 0.10) reflects the legacy proxy/introduction habit. Verification converts proxy matches and re-verifies commitments, commitment converts verified traction and erodes to verified traction when repeated without fresh diligence, and proxy screening keeps or regresses the screen; this is illustrative, not an investment model or empirical forecast.

## StateSpaceBlock

# Hidden states s: s[0]=unverified proxy match, s[1]=verified traction, s[2]=traction-backed commitment
# Observations o: o[0]=proxy signals only, o[1]=verified traction numbers, o[2]=traction-backed meeting or check
# Actions u: u[0]=screen on proxies, u[1]=verify traction numbers, u[2]=commit to a meeting or early check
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

# A: noisy readout of the screening basis. Columns s0/s1/s2 sum to 1. An unverified
# proxy match (s0) produces proxy signals (0.57) but also pseudo-traction noise from
# unverified charts and pitches that looks like hard numbers (0.35), and rarely a
# commitment readout (0.08). Verified traction (s1) reads sharply as traction numbers
# (0.84) with small proxy-only noise (0.08) and early meeting chatter (0.08). A
# traction-backed commitment (s2) reads as o2 (0.63) with ongoing metric reporting as o1
# (0.19) and lingering proxy chatter as o0 (0.18).
A={
  (0.57, 0.08, 0.18),
  (0.35, 0.84, 0.19),
  (0.08, 0.08, 0.63)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 screen on proxies (legacy habit): keeps proxy matches unverified (0.86 from s0),
# regresses verified traction back to proxies (0.54 to s0, 0.34 s1), and erodes commitments
# (0.38 s0, 0.42 s1, 0.20 s2).
# u1 verify traction numbers: converts proxy matches into verified traction (0.67 to s1,
# 0.17 to s2, 0.16 staying proxy), sustains verified traction and thesis ranking (0.58 s1,
# 0.36 s2), and
# re-verifies commitments with diligence churn (0.48 s2, 0.44 s1, 0.08 s0).
# u2 commit to a meeting or early check: stalls from proxies (0.68 stays s0, 0.22 s1, 0.10 s2),
# converts verified traction into commitment (0.73 to s2, 0.22 s1), and repeated commitments
# without fresh verification erode commitment back toward verified traction (0.44 to s1,
# 0.50 staying s2, 0.06 to s0).
B={
  ( (0.86, 0.54, 0.38),
    (0.10, 0.34, 0.42),
    (0.04, 0.12, 0.20) ),
  ( (0.16, 0.06, 0.08),
    (0.67, 0.58, 0.44),
    (0.17, 0.36, 0.48) ),
  ( (0.68, 0.05, 0.06),
    (0.22, 0.22, 0.44),
    (0.10, 0.73, 0.50) )
}

# C: log preferences; proxy-only signals penalized, verified numbers valued modestly, traction-backed commitment best.
C={(-2.20, 0.20, 2.80)}

# D: starts mostly on the unverified proxy state with meaningful uncertainty, matching today's name/school/employer/intro screen.
D={(0.79, 0.14, 0.07)}

# E: habit prior leans strongly toward proxy/introduction screening.
E={(0.67, 0.23, 0.10)}

## Equations

# Generative model for Traction-First Seed Screen:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.20 q(o0 | u) +0.20 q(o1 | u) +2.80 q(o2 | u), with C = (-2.20, 0.20, 2.80).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.67, 0.23, 0.10).
#
# Proxy screening (u0) is the legacy habit: it keeps proxy matches opaque (0.86 s0), regresses
# verified traction (0.54 to s0) and commitments (0.38 s0, 0.42 s1), and is never policy-argmax
# on the 231-point grid. Verifying traction (u1) converts proxy matches into verified numbers
# (0.67 to s1 from s0, 0.16 still proxy), sustains verified traction (0.58 s1, 0.36 s2), and re-verifies
# commitments with diligence churn (0.48 s2, 0.44 s1 from s2). Committing to a meeting or early
# check (u2) converts verified traction into commitment (0.73 to s2 from s1), stalls from
# proxies (0.68 s0), and erodes under repeated commitments without fresh verification (0.44 to
# s1, 0.50 s2 from s2). Proxy matches emit pseudo-traction readouts (A[o1|s0]=0.35) while
# verified traction reads sharply (A[o1|s1]=0.84), so verification status must be inferred.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M34.json and the manuscript worked-example table; they
# are not hand-copied here.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=14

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
num_timesteps: 14

## Footer

Traction-First Seed Screen v4 - GNN representation of a16z Big Ideas 2027 idea M34 (Jacqueline Young: "Revenue is the new pre-seed").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
