# GNN Model: Permissioned Seed-Round Matching

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Permissioned Seed-Round Matching

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the function-call fundraise in "The fundraise becomes a function call", where a seed-stage founder chooses how to bring her round to market. Hidden state s is the round's stage: unmatched and invisible to matching capital (s0), in a private verified permissioned match (s1), or answered by capital at a milestone with terms and bidders (s2); observations o are noisy readouts of silence or a slow pipeline (o0), qualified investor engagement (o1), and terms and bidders (o2). Actions u are working the manual list and close follow-through (u0), invoking the private verified permissioned call (u1), and listing publicly for sale (u2, an illustrative dominated foil because the essay treats being visibly for sale as a bad signal). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, while D=(0.74, 0.19, 0.07) starts mostly unmatched with meaningful uncertainty before verified data or a matching call exists. Because the round's stage is only visible through delayed, noisy market responses, the founder must infer it: manual list-building is the pragmatic first step from an unmatched round and sustains cleared terms, the permissioned call converts an inferred private match into terms and renews staging for the next milestone, and public listing is never EFE-optimal because its leakage erodes matched and cleared states. The seed-0 run uses manual outreach (u0) seven times and the permissioned call (u1) five times (max share 0.583) across the 12-step cycle, while public listing (u2) is never chosen and never optimal over the belief simplex. This is an illustrative model, not an empirical forecast of fundraising outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=unmatched round, s[1]=permissioned match in progress, s[2]=capital answers at the milestone
# Observations o: o[0]=silence or slow pipeline, o[1]=qualified investor engagement, o[2]=terms and bidders
# Actions u: u[0]=work the manual list, u[1]=invoke the permissioned call, u[2]=list publicly for sale (illustrative foil)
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

# A: noisy readout of the round's matching stage. Columns s0/s1/s2 sum to 1; an unmatched
# round produces mostly silence (0.60) with some qualified-engagement noise (0.28); a
# permissioned match produces qualified engagement (0.64) with some terms noise (0.18);
# cleared terms produce terms and bidders (0.70) with some engagement noise (0.25).
A={
  (0.60, 0.18, 0.05),
  (0.28, 0.64, 0.25),
  (0.12, 0.18, 0.70)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# Action 0 = work the manual list: slow but useful early; from s0 it advances 0.52 to s1
# with 0.28 staying unmatched, from s1 it mostly stays in s1 (0.56) and slowly progresses
# (0.31 to s2), and from s2 it sustains cleared terms (0.39) with 0.42 in s1.
# Action 1 = invoke the permissioned call: spread, probe-like transitions; from s0 it is
# mixed (0.32/0.56/0.12), from s1 it converts to terms (0.58 to s2), and from s2 it renews
# the next milestone by returning mass to s0/s1 (0.37/0.35) while keeping 0.28 in s2; its
# mixed columns make it the highest-mean-IG action.
# Action 2 = list publicly for sale: leaks the for-sale signal, moves heavily toward s0
# from s0/s1/s2 (0.56/0.40/0.52) and never dominates; it is an illustrative dominated foil.
B={
  ( (0.28, 0.13, 0.19),
    (0.52, 0.56, 0.42),
    (0.20, 0.31, 0.39) ),
  ( (0.32, 0.11, 0.37),
    (0.56, 0.31, 0.35),
    (0.12, 0.58, 0.28) ),
  ( (0.56, 0.40, 0.52),
    (0.33, 0.44, 0.42),
    (0.11, 0.16, 0.06) )
}

# C: log preferences that favor a cleared round: o0 < o1 < o2.
C={(-2.6, 0.4, 2.2)}

# D: start unmatched with the manual process, with meaningful uncertainty.
D={(0.74, 0.19, 0.07)}

# E: habit prior tilted toward the manual list-and-email raise.
E={(0.58, 0.27, 0.15)}

## Equations

# Generative model for Permissioned Seed-Round Matching:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=unmatched round, s1=permissioned match in progress, s2=capital answers at the milestone},
# o in {o0=silence or slow pipeline, o1=qualified investor engagement, o2=terms and bidders},
# u in {u0=work the manual list, u1=invoke the permissioned call, u2=list publicly for sale}.
# A[o, s] = P(o | s) is the noisy readout of round stage; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.6 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.6, 0.4, 2.2).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.58, 0.27, 0.15).
# Worked one-step values at the initial prior D = (0.74, 0.19, 0.07):
#    u0: EU= 0.159, IG=0.193, neg-EFE= 0.352, q(pi)=0.870
#    u1: EU= 0.086, IG=0.195, neg-EFE= 0.281, q(pi)=0.130
#    u2: EU=-0.383, IG=0.168, neg-EFE=-0.215, q(pi)=0.000
# The pragmatic term rewards terms and bidders (o2) and penalizes silence (o0); the epistemic
# term rewards outcomes that separate unmatched, matched, and cleared stages. Over the 21x21
# belief simplex u1 is IG-optimal in 190/231 grid beliefs (highest mean IG 0.214), u0 in 41,
# and u2 in 0; u2 is also EFE-optimal in 0/231 grid beliefs and is a deliberate dominated foil
# reflecting the essay's warning that being visibly for sale is a bad signal.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u0 (manual
# list/follow-through); at high belief in s1 it selects u1 (permissioned call). On seed 0 the
# rollout is [0,0,0,1,0,0,1,1,0,1,0,1] (counts [7,5,0], max share 0.583), with switches following
# observations across the discover-verify-stage-close cycle.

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

Permissioned Seed-Round Matching v3 - GNN representation of a16z Big Ideas 2027 idea M33 (Andrew Lee: "The fundraise becomes a function call").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
