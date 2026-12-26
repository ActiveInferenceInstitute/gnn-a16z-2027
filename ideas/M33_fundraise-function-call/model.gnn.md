# GNN Model: Permissioned Seed-Round Matching

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Permissioned Seed-Round Matching

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the function-call fundraise in “The fundraise becomes a function call”, where a seed-stage founder chooses how to bring her round to market. Hidden state s is the round’s private matching stage: unmatched and invisible to matching capital (s0), in a permissioned verified match (s1), or answered by capital at a milestone with terms and bidders (s2); observations o are noisy readouts of silence or slow pipeline (o0), qualified investor engagement (o1), and terms and bidders (o2). Actions u are working the manual list and close follow-through (u0), invoking the private verified permissioned call (u1), and listing publicly for sale (u2, the essay’s visibly-for-sale signal). C=(-2.5, 0.8, 2.4) orders o0 < o1 < o2, D=(0.74, 0.17, 0.09) starts mostly unmatched, and E=(0.64, 0.25, 0.11) preserves the habit of manual list-and-email fundraising. Privacy makes an active permissioned match often look like silence (A[o0|s1]=0.26), manual follow-through is needed to close and sustain terms, the permissioned call drives discover-verify-stage and renews at the next milestone, and public listing is mostly leakage that wins expected free energy only in a narrow unmatched corner; this is illustrative, not an empirical forecast.

## StateSpaceBlock

# Hidden states s: s[0]=unmatched round, s[1]=permissioned match in progress, s[2]=capital answers at the milestone
# Observations o: o[0]=silence or slow pipeline, o[1]=qualified investor engagement, o[2]=terms and bidders
# Actions u: u[0]=work the manual list, u[1]=invoke the permissioned call, u[2]=list publicly for sale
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

# A: noisy readout of the round's private matching stage. Columns s0/s1/s2 sum to 1.
# An unmatched round (s0) produces mostly silence (0.64) with slow-email engagement noise
# (0.30) and a rare bluff of terms (0.06). A permissioned match in progress (s1) reads as
# qualified engagement (0.66), but because the call is private and permissioned it often
# looks like silence to outside observers (0.26) and can show early terms chatter (0.08).
# Cleared terms (s2) read as terms and bidders (0.72), with signing delay reading as
# qualified engagement (0.26) and confidentiality as silence (0.02).
A={
  (0.64, 0.26, 0.02),
  (0.30, 0.66, 0.26),
  (0.06, 0.08, 0.72)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 work the manual list: slow discovery from s0 (0.44 stays s0, 0.44 to s1, 0.12 to s2),
# close and diligence follow-through from s1 (0.38 to s2, 0.48 staying s1), and the person
# who signs sustaining cleared terms from s2 (0.64 s2, 0.30 s1, 0.06 s0).
# u1 invoke the permissioned call: verify, discover, and stage from s0 (0.62 to s1, 0.18
# to s2, only 0.20 left unmatched), stage first believer/lead/multistage same-day from s1
# (0.60 to s2, 0.34 s1), and renew the next milestone from s2 (0.24 s0, 0.42 s1, 0.34 s2).
# u2 list publicly for sale: visible-for-sale leakage. From s0 it broadcasts noisily across
# states (0.33/0.37/0.30), high in information gain and noisy bids; from s1 it leaks back
# to s0 (0.46, 0.34 s1, 0.20 s2); from s2 it invites renegotiation (0.28 s0, 0.44 s1, 0.28 s2).
B={
  ( (0.44, 0.14, 0.06),
    (0.44, 0.48, 0.30),
    (0.12, 0.38, 0.64) ),
  ( (0.20, 0.06, 0.24),
    (0.62, 0.34, 0.42),
    (0.18, 0.60, 0.34) ),
  ( (0.33, 0.46, 0.28),
    (0.37, 0.34, 0.44),
    (0.30, 0.20, 0.28) )
}

# C: log preferences; silence/slow pipeline penalized, qualified engagement valued, terms and bidders best.
C={(-2.50, 0.80, 2.40)}

# D: starts mostly unmatched with meaningful uncertainty before verified data or a permissioned call exists.
D={(0.74, 0.17, 0.09)}

# E: habit prior tilted strongly toward the manual list-and-email raise.
E={(0.64, 0.25, 0.11)}

## Equations

# Generative model for Permissioned Seed-Round Matching:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.50 q(o0 | u) +0.80 q(o1 | u) +2.40 q(o2 | u), with C = (-2.50, 0.80, 2.40).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.64, 0.25, 0.11).
#
# Manual list work and close follow-through (u0) is slow for discovery from s0 (0.44 stays s0)
# but converts engagement to terms from s1 (0.38 to s2) and provides the person who signs to
# sustain cleared terms from s2 (0.64 s2, 0.30 s1). The permissioned call (u1) is the discover-verify-
# stage engine from s0 (0.62 to s1) and s1 (0.60 to s2), and renews staging for the next
# milestone from s2 (0.24 s0, 0.42 s1, 0.34 s2). Public listing (u2) leaks the visibly-for-sale
# signal and erodes matched and cleared states (0.46 to s0 from s1; 0.28 s0, 0.44 s1 from s2);
# its noisy broadcast wins policy argmax only in a narrow unmatched corner (7 of 231 grid
# beliefs at gamma 16), not at the prior D. Privacy also makes a live permissioned match
# often read as silence (A[o0|s1]=0.26).
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M33.json and the manuscript worked-example table; they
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

Permissioned Seed-Round Matching v4 - GNN representation of a16z Big Ideas 2027 idea M33 (Andrew Lee: "The fundraise becomes a function call").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
