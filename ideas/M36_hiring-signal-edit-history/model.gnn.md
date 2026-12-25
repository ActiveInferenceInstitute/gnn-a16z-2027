# GNN Model: Revision-History Talent Signal

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Revision-History Talent Signal

## ModelAnnotation

A compact illustrative categorical Active Inference model of the revision-history thesis in "The hiring signal is in the edit history", where the decision maker is a recruiter or hiring manager choosing how to evaluate a candidate when AI can produce a polished memo or prototype for anyone. Hidden state s tracks what the evaluation has revealed about process: a polished output with opaque process (s0), revision behavior observed under a flawed-answer exercise (s1), or verified intervention judgment where edit history shows where to intervene and what to interrogate (s2). Observations o are noisy readouts of evaluation: the finished product only (o0), revision moves and rationale (o1), and confirmed intervention judgment (o2). Actions u are judge the finished artifact (u0), run a revision interview with a plausible AI-generated answer containing a consequential flaw (u1), and center revision history in the hiring decision (u2). C=(-2.2, 0.35, 2.45) orders o0 < o1 < o2, and D=(0.70, 0.22, 0.08) starts with most mass on the opaque-process state with meaningful uncertainty, reflecting that candidates present finished products that look the same on paper. Because process quality is hidden behind a polished artifact, the evaluator must infer whether revision behavior has been surfaced and whether intervention judgment is verified before choosing an evaluation action: run a revision interview to surface moves, center revision history once behavior is observed, and keep interviewing to sustain verification. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecast or a validated selection instrument.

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

# A: noisy readout of what evaluation has revealed about process; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = judge the finished artifact, action 1 = run a revision interview,
# action 2 = center revision history in hiring.
B={
  ( (0.78, 0.45, 0.25),
    (0.17, 0.42, 0.45),
    (0.05, 0.13, 0.30) ),
  ( (0.14, 0.06, 0.04),
    (0.78, 0.68, 0.42),
    (0.08, 0.26, 0.54) ),
  ( (0.70, 0.04, 0.10),
    (0.22, 0.16, 0.55),
    (0.08, 0.80, 0.35) )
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
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.2, 0.35, 2.45).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (intervention judgment confirmed)
# and away from o0; the epistemic term IG(u) rewards revision interviews and edit-history
# review whose outcomes distinguish polished output from verified intervention judgment.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy selects u1 (revision
# interview); at high belief in s1 it selects u2 (center revision history); at high belief
# in s2 it returns to u1 to sustain verification, switching back to u2 when verification
# decays toward observed revisions.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=9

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
num_timesteps: 9

## Footer

Revision-History Talent Signal v2 - GNN representation of a16z Big Ideas 2027 idea M36 (Charlie Keinath: "The hiring signal is in the edit history").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
