# GNN Model: Revision-History Talent Signal

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Revision-History Talent Signal

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the revision-history thesis in "The hiring signal is in the edit history", where a recruiter or hiring manager chooses how to evaluate a candidate when AI can produce a polished memo or prototype for anyone. Hidden state s tracks what evaluation has revealed about process: a polished output with opaque process (s0), revision behavior observed under a flawed-answer exercise (s1), or verified intervention judgment where edit history shows where to intervene and what to interrogate (s2); observations o are noisy readouts of the finished product only (o0), revision moves and rationale (o1), and confirmed intervention judgment (o2). Actions u are judging the finished artifact (u0, an illustrative dominated foil), running a revision interview with a plausible AI-generated answer containing a consequential flaw (u1), and centering revision history in the hiring decision (u2). C=(-2.2, 0.35, 2.45) orders o0 < o1 < o2, while D=(0.70, 0.22, 0.08) starts mostly on the opaque-process state with meaningful uncertainty, reflecting that candidates present finished products that look the same on paper. Because process quality is hidden behind a polished artifact, the evaluator must infer whether revision behavior has been surfaced and whether intervention judgment is verified: the revision interview has the highest mean information gain and is selected under early uncertainty, centering revision history converts inferred revision behavior into verified intervention judgment, and interviewing again sustains verification when repeated centering would erode it. The seed-0 run uses revision interviews (u1) seven times and revision-history-centered decisions (u2) five times (max share 0.583) as artifact and revision readouts revise belief, while judging the finished artifact (u0) is never EFE-optimal over the belief simplex and remains the artifact-only foil. This is an illustrative model, not an empirical forecast or a validated selection instrument.

## StateSpaceBlock

# Hidden states s: s[0]=polished output with opaque process, s[1]=revision behavior observed, s[2]=verified intervention judgment
# Observations o: o[0]=finished product only, o[1]=revision moves and rationale, o[2]=intervention judgment confirmed
# Actions u: u[0]=judge the finished artifact (illustrative foil), u[1]=run a revision interview, u[2]=center revision history in hiring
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

# A: noisy readout of what evaluation has revealed about process. Columns s0/s1/s2 sum to 1;
# opaque-process artifacts read mostly as finished product only (0.48) with noisy revision
# or judgment leakage (0.36/0.16); observed revision behavior reads sharply as revision moves
# and rationale (0.95, with only 0.01 in finished product and 0.04 in confirmed judgment);
# verified intervention judgment reads as confirmed judgment (0.68) with some revision
# rationale (0.22) and finished-product noise (0.10).
A={
  (0.48, 0.01, 0.10),
  (0.36, 0.95, 0.22),
  (0.16, 0.04, 0.68)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# Action 0 = judge the finished artifact: keeps opaque process in s0 (0.79); from s1 it
# regresses to s0 (0.43) or stays in s1 (0.39); from s2 it regresses to s0 (0.33) or s1
# (0.40) with 0.27 left in s2.
# Action 1 = run a revision interview: spread, probe-like transitions that almost always
# surface revisions from s0 (0.65 to s1, only 0.03 left opaque), keep mass across revision
# behavior and verified judgment from s1 (0.47 s1, 0.44 s2) and from s2 (0.54 s1, 0.39 s2);
# its mixed columns make it the highest-mean-IG action.
# Action 2 = center revision history in hiring: stalls from opaque process (0.65 back to
# s0), converts observed revision behavior into verified judgment (0.78 to s2), and repeated
# centering without a fresh revision interview erodes verification back to observed
# revisions (0.66 to s1).
B={
  ( (0.79, 0.43, 0.33),
    (0.14, 0.39, 0.40),
    (0.07, 0.18, 0.27) ),
  ( (0.03, 0.09, 0.07),
    (0.65, 0.47, 0.54),
    (0.32, 0.44, 0.39) ),
  ( (0.65, 0.01, 0.09),
    (0.28, 0.21, 0.66),
    (0.07, 0.78, 0.25) )
}

# C: log preferences that favor verified intervention judgment: o0 < o1 < o2.
C={(-2.2, 0.35, 2.45)}

# D: start with most mass on polished output with opaque process, with meaningful uncertainty.
D={(0.70, 0.22, 0.08)}

# E: habit prior tilted toward judging finished artifacts.
E={(0.56, 0.30, 0.14)}

## Equations

# Generative model for Revision-History Talent Signal:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=polished output with opaque process, s1=revision behavior observed, s2=verified intervention judgment},
# o in {o0=finished product only, o1=revision moves and rationale, o2=intervention judgment confirmed},
# u in {u0=judge the finished artifact, u1=run a revision interview, u2=center revision history in hiring}.
# A[o, s] = P(o | s) is the noisy readout of process evidence; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.2 q(o0 | u) + 0.35 q(o1 | u) + 2.45 q(o2 | u), with C = (-2.2, 0.35, 2.45).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.56, 0.30, 0.14).
# Worked one-step values at the initial prior D = (0.70, 0.22, 0.08):
#    u0: EU=-0.107, IG=0.215, neg-EFE= 0.109, q(pi)=0.000
#    u1: EU= 0.757, IG=0.328, neg-EFE= 1.084, q(pi)=1.000
#    u2: EU= 0.237, IG=0.304, neg-EFE= 0.541, q(pi)=0.000
# The pragmatic term rewards confirmed intervention judgment (o2) and revision moves (o1)
# while penalizing the finished product alone (o0); the epistemic term rewards outcomes that
# separate opaque process, observed revisions, and verified judgment. Over the 21x21 belief
# simplex u1 has the highest mean IG (0.336) and is IG-optimal in 152/231 grid beliefs (u2 78,
# u0 1); at pure s2 u0 has essentially the same IG as u1 (0.341 vs 0.340) but is pragmatically
# dominated. u0 is never EFE-optimal anywhere on the simplex (0/231) and is a deliberate foil.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (revision
# interview); at high belief in s1 it selects u2 (center revision history). On seed 0 the
# rollout is [1,2,1,2,1,1,1,2,1,2,2,1] (counts [0,7,5], max share 0.583), with switches driven
# by noisy artifact and revision observations rather than fixed cycling.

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

Revision-History Talent Signal v3 - GNN representation of a16z Big Ideas 2027 idea M36 (Charlie Keinath: "The hiring signal is in the edit history").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
