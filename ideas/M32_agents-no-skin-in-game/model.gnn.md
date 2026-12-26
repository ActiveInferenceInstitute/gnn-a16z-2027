# GNN Model: Accountable-Cofounder Escalation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Accountable-Cofounder Escalation

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the skin-in-the-game argument in “Your agents don’t have skin in the game”, where a solo founder allocates a decision among an AI execution agent (u0), a trusted accountable counterpart (u1), and a binding shared-consequence arrangement (u2). Hidden state s tracks accountability status: s0 an unchecked assumption or avoidance pattern, s1 an accountable challenge engaged, and s2 a shared-consequence commitment. Observations o are noisy readouts of stake-free agreement or avoidance (o0), a trusted objection raised (o1), and a shared decision with stakes (o2), with unchecked assumptions often mimicking objections (A[o1|s0]=0.49) and shared commitments mostly reading as shared decisions (A[o2|s2]=0.86). Log-preferences C=(-2.9, 0.6, 2.6) rank o0 < o1 < o2, prior D=(0.63, 0.25, 0.12) starts mostly unchecked, and habit E=(0.58, 0.29, 0.13) leans toward asking the agent first. Each action has a domain failure mode: asking the agent preserves shared commitment for cheap execution checks but rationalizes avoidance elsewhere, consulting surfaces and renews challenges, and binding converts a live challenge into shared stakes while over-binding erodes it; this is illustrative, not an empirical forecast.

## StateSpaceBlock

# Hidden states s: s[0]=unchecked assumption or avoidance, s[1]=accountable challenge engaged, s[2]=shared-consequence commitment
# Observations o: o[0]=stake-free agreement or avoidance, o[1]=trusted objection raised, o[2]=shared decision with stakes
# Actions u: u[0]=ask the agent, u[1]=consult an accountable counterpart, u[2]=bind a counterpart into the outcome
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

# A: P(o | s); rows o0/o1/o2, columns s0/s1/s2; every column sums to 1. An unchecked
# assumption (s0) often produces loud agent-style challenges that read like trusted
# objections (0.49), almost never as a shared decision (0.04), and reads as stake-free
# agreement or avoidance 0.47 of the time. An accountable challenge (s1) reads mostly as
# objection (0.66) but can look like stake-free agreement when ignored (0.19) or a
# premature shared decision (0.15). A shared commitment (s2) reads as o2 (0.86) while
# ongoing disagreement still reads as o1 (0.12) and stake-free noise as o0 (0.02).
A={
  (0.47, 0.19, 0.02),
  (0.49, 0.66, 0.12),
  (0.04, 0.15, 0.86)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 ask the agent: cheap execution and technical stress-testing. From s2 it mostly
# preserves shared commitment (0.65 staying s2, 0.27 to s1, 0.08 to s0); from s0 it stays
# unchecked (0.75) though a genuine technical catch can still prompt consultation (0.22 to s1);
# from s1 it substitutes stake-free validation for the human challenge
# (0.54 to s0, 0.38 s1, 0.08 s2).
# u1 consult an accountable counterpart: surfaces objections from s0 (0.56 to s1, 0.09 to
# s2), deepens s1 (0.64 s1, 0.24 s2), and renews candor from s2 (0.39 to s1, 0.55 staying s2).
# u2 bind a counterpart into the outcome: premature from s0 (0.58 stays unchecked), converts
# an engaged challenge at s1 into shared commitment (0.72 to s2), and repeated binding or
# cap-table churn from s2 erodes shared commitment (0.55 to s1, 0.30 staying s2, 0.15 to s0).
B={
  ( (0.75, 0.54, 0.08),
    (0.22, 0.38, 0.27),
    (0.03, 0.08, 0.65) ),
  ( (0.35, 0.12, 0.06),
    (0.56, 0.64, 0.39),
    (0.09, 0.24, 0.55) ),
  ( (0.58, 0.04, 0.15),
    (0.27, 0.24, 0.55),
    (0.15, 0.72, 0.30) )
}

# C: log preferences; o0 << o1 < o2, punishing an unchecked weekend-build assumption most.
C={(-2.90, 0.60, 2.60)}

# D: solo founder starts mostly on an unchecked assumption with some advisory and rare shared commitments.
D={(0.63, 0.25, 0.12)}

# E: habit prior reflects the default of asking the always-available agent first.
E={(0.58, 0.29, 0.13)}

## Equations

# Generative model for Accountable-Cofounder Escalation:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.90 q(o0 | u) +0.60 q(o1 | u) +2.60 q(o2 | u), with C = (-2.90, 0.60, 2.60).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.58, 0.29, 0.13).
#
# Asking the agent (u0) is not a dummy foil: inside an already shared commitment (s2) it is
# the cheap execution move that preserves shared consequences (0.65 s2), while from s0 it
# rationalizes avoidance (0.75 s0, 0.22 to s1 when it catches a real technical flaw) and from s1
# it crowds out the human challenge (0.54 to s0).
# Consulting (u1) is the candor-probing move that surfaces objections from s0 (0.56 to s1),
# deepens a live challenge (0.64 s1), and renews candor from s2 (0.39 s1, 0.55 s2). Binding
# (u2) is the commitment move that converts a live challenge at s1 into shared stakes (0.72
# to s2), stalls from s0 (0.58 s0), and erodes shared commitment under repeated binding from
# s2 (0.55 to s1). Unchecked assumptions can sound like objections (A[o1|s0]=0.49) and shared
# commitments still show disagreement (A[o1|s2]=0.12), so the founder must infer accountability status.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M32.json and the manuscript worked-example table; they
# are not hand-copied here.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10

## Footer

Accountable-Cofounder Escalation v4 - GNN representation of a16z Big Ideas 2027 idea M32 (Emily Bennett: "Your agents don’t have skin in the game").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
