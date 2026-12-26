# GNN Model: Revision-History Talent Signal

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Revision-History Talent Signal

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the revision-history thesis in “The hiring signal is in the edit history”, where a recruiter or hiring manager chooses how to evaluate a candidate when AI can produce a polished memo or prototype for anyone. Hidden state s tracks what evaluation has revealed about process: a polished output with opaque process (s0), revision behavior observed under a flawed-answer exercise (s1), or verified intervention judgment (s2); observations o are noisy readouts of the finished product only (o0), revision moves and rationale (o1), and confirmed intervention judgment (o2). Actions u are judging the finished artifact (u0), running a revision interview with a plausible AI-generated answer containing a consequential flaw (u1), and centering revision history in the hiring decision (u2); C=(-2.6, 0.5, 2.9) ranks o0 < o1 < o2, D=(0.72, 0.20, 0.08) starts mostly opaque, and E=(0.58, 0.30, 0.12) tilts toward artifact judging. Polished artifacts can mimic fluent revision rationale (A[o1|s0]=0.34), observed revisions can still read like a finished product (A[o0|s1]=0.28), and verified judgment reads sharply as confirmed judgment (A[o2|s2]=0.86) with some visible process (A[o1|s2]=0.12) and rare artifact-only misreading (A[o0|s2]=0.02); the interview surfaces behavior, centering converts it into verified judgment while repeated centering without fresh interviews calcifies, and artifact judging regresses; this is illustrative, not a validated selection instrument or empirical forecast.

## StateSpaceBlock

# Hidden states s: s[0]=polished output with opaque process, s[1]=revision behavior observed, s[2]=verified intervention judgment
# Observations o: o[0]=finished product only, o[1]=revision moves and rationale, o[2]=intervention judgment confirmed
# Actions u: u[0]=judge the finished artifact, u[1]=run a revision interview, u[2]=center revision history in hiring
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

# A: noisy readout of what evaluation has revealed about process. Columns s0/s1/s2 sum
# to 1. A polished artifact with opaque process (s0) reads as finished product only (0.58)
# while its fluency can mimic revision rationale (0.34) and rarely confirmed judgment (0.08).
# Observed revision behavior (s1) reads as revision moves and rationale (0.58), with shallow
# rationale collapsing to finished product (0.28) and some judgment leakage (0.14). Verified
# intervention judgment (s2) reads sharply as confirmed judgment (0.86), with process still
# visible as revision rationale (0.12) and rare artifact-only misreading (0.02).
A={
  (0.58, 0.28, 0.02),
  (0.34, 0.58, 0.12),
  (0.08, 0.14, 0.86)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 judge the finished artifact: keeps opaque process (0.80 from s0), regresses observed
# revisions to artifact-only (0.50 to s0, 0.36 s1), and erodes verified judgment (0.34 s0,
# 0.44 s1, 0.22 s2).
# u1 run a revision interview: almost always surfaces revisions from s0 (0.62 to s1, 0.16
# to s2, 0.22 left opaque), keeps mass across observed revisions and verified judgment from
# s1 (0.46 s1, 0.46 s2, 0.08 s0), and refreshes verification from s2 (0.44 s1, 0.46 s2, 0.10 s0).
# u2 center revision history in hiring: stalls less from opaque process (0.52 stays s0,
# 0.32 s1, 0.16 s2), converts observed revisions into verified judgment from s1 (0.76 to s2, 0.20 s1),
# and repeated centering without a fresh interview calcifies/erodes from s2 (0.56 to s1,
# 0.32 s2, 0.12 s0).
B={
  ( (0.80, 0.50, 0.34),
    (0.13, 0.36, 0.44),
    (0.07, 0.14, 0.22) ),
  ( (0.22, 0.08, 0.10),
    (0.62, 0.46, 0.44),
    (0.16, 0.46, 0.46) ),
  ( (0.52, 0.04, 0.12),
    (0.32, 0.20, 0.56),
    (0.16, 0.76, 0.32) )
}

# C: log preferences; finished-product-only strongly penalized, revision rationale valued, confirmed intervention judgment best.
C={(-2.60, 0.50, 2.90)}

# D: starts mostly on polished output with opaque process and meaningful uncertainty.
D={(0.72, 0.20, 0.08)}

# E: habit prior tilts toward judging finished artifacts.
E={(0.58, 0.30, 0.12)}

## Equations

# Generative model for Revision-History Talent Signal:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.60 q(o0 | u) +0.50 q(o1 | u) +2.90 q(o2 | u), with C = (-2.60, 0.50, 2.90).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.58, 0.30, 0.12).
#
# Judging the finished artifact (u0) is the legacy habit: it keeps process opaque from s0
# (0.80), regresses observed revisions to artifact-only (0.50 to s0 from s1), and erodes
# verified judgment (0.34 s0, 0.44 s1 from s2). A revision interview (u1) surfaces revisions
# from s0 (0.62 to s1, only 0.22 left opaque), keeps mass across observed revisions and
# verified judgment from s1 (0.46 s1, 0.46 s2), and refreshes verification from s2 (0.44 s1,
# 0.46 s2). Centering revision history (u2) converts observed revision behavior into verified
# intervention judgment (0.76 to s2 from s1), stalls less from opaque process (0.52 s0, 0.32 s1,
# 0.16 s2), and
# calcifies/erodes from s2 under repeated centering without a fresh interview (0.56 to s1).
# Polished artifacts can mimic fluent rationale (A[o1|s0]=0.34), while verified judgment reads
# sharply as confirmed judgment (A[o2|s2]=0.86) with rare artifact-only misreading (A[o0|s2]=0.02).
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M36.json and the manuscript worked-example table; they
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

Revision-History Talent Signal v4 - GNN representation of a16z Big Ideas 2027 idea M36 (Charlie Keinath: "The hiring signal is in the edit history").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
