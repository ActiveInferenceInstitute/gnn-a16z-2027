# GNN Model: Permissioned Seed-Round Matching

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Permissioned Seed-Round Matching

## ModelAnnotation

A compact illustrative categorical Active Inference model of the function-call fundraise thesis in "The fundraise becomes a function call", where the decision maker is a seed-stage founder choosing how to bring her round to market. Hidden state s tracks where the round stands: unmatched and invisible to matching capital (s0), in a private permissioned match with verified information (s1), or answered by capital at a milestone with terms and bidders (s2). Observations o are noisy readouts of market response: silence or a slow manual pipeline (o0), qualified investor engagement (o1), and terms and bidders (o2). Actions u are work the manual list with a hundred emails (u0), invoke the private verified permissioned matching call (u1), and list publicly for sale (u2). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, and D=(0.86, 0.10, 0.04) starts unmatched with meaningful uncertainty because a round begins with manual list-building and no verified match yet exists. Because the round's stage is only visible through delayed and noisy market responses, the founder must infer whether the round is truly unmatched, in a private match, or clearing with terms before choosing a route to market. The resulting policy is state-contingent: public listing can quickly create engagement when belief is strongly unmatched but its leakage gives way to the permissioned call once qualified engagement is inferred, and the call then stages and renews the round across milestones while manual list-building stays slow. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecast of fundraising outcomes.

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

# A: noisy readout of the round's matching state; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = work the manual list, action 1 = invoke the permissioned call,
# action 2 = list publicly for sale.
B={
  ( (0.74, 0.35, 0.55),
    (0.20, 0.50, 0.35),
    (0.06, 0.15, 0.10) ),
  ( (0.28, 0.05, 0.45),
    (0.62, 0.38, 0.30),
    (0.10, 0.57, 0.25) ),
  ( (0.06, 0.32, 0.50),
    (0.74, 0.34, 0.32),
    (0.20, 0.34, 0.18) )
}

# C: log preferences that favor a cleared round: o0 < o1 < o2.
C={(-2.6, 0.4, 2.2)}

# D: start unmatched with the manual process, with meaningful uncertainty.
D={(0.86, 0.10, 0.04)}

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
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.6, 0.4, 2.2).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (terms and bidders) and away from
# o0; the epistemic term IG(u) rewards actions whose outcomes clarify whether the round is
# unmatched, in a verified match, or clearing with terms.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy may select u2 (public
# listing) to break into engagement; at high belief in s1 it selects u1 (permissioned call);
# at high belief in s2 it keeps using u1 to renew staging until mass returns to s0 or s1.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=8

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
num_timesteps: 8

## Footer

Permissioned Seed-Round Matching v2 - GNN representation of a16z Big Ideas 2027 idea M33 (Andrew Lee: "The fundraise becomes a function call").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
