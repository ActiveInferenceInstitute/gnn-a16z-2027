# GNN Model: Permissioned Seed-Round Matching

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Permissioned Seed-Round Matching

## ModelAnnotation

A compact categorical Active Inference model of the function-call fundraise thesis in "The fundraise becomes a function call". The decision maker is a seed-stage founder choosing how to bring her round to market. Hidden state s tracks where the round stands: unmatched and invisible to matching capital (s0), in a private permissioned match with verified information (s1), or answered by capital at a milestone with terms and bidders (s2). Observations o are noisy readouts of the market response: silence or a slow manual pipeline (o0), qualified investor engagement (o1), and terms and bidders (o2). Actions u are work the manual list with a hundred emails (u0), invoke the private verified permissioned matching call (u1), and list publicly for sale (u2). The preference vector C favors a cleared round over qualified engagement over silence, and D starts with most mass on the unmatched state. The model is an illustrative decision architecture, not an empirical forecast for any fundraising market.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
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

# A: noisy readout of the round's matching state; columns are P(o | s) and sum to 1.
A={
  (0.83, 0.12, 0.03),
  (0.13, 0.74, 0.14),
  (0.04, 0.14, 0.83)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = manual list, action 1 = permissioned call, action 2 = public listing.
B={
  ( (0.74, 0.30, 0.10),
    (0.21, 0.60, 0.30),
    (0.05, 0.10, 0.60) ),
  ( (0.17, 0.05, 0.03),
    (0.70, 0.55, 0.22),
    (0.13, 0.40, 0.75) ),
  ( (0.30, 0.22, 0.12),
    (0.52, 0.53, 0.33),
    (0.18, 0.25, 0.55) )
}

# C: log preferences that favor a cleared round: o0 < o1 < o2.
C={(-2.8, 0.5, 2.3)}

# D: start unmatched with the manual process.
D={(0.75, 0.17, 0.08)}

# E: habit prior tilted toward the manual list-and-email raise.
E={(0.58, 0.27, 0.15)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes how a raise moves: manual outreach (u0) is slow, the permissioned call (u1) advances a verified match toward a cleared round, and public listing (u2) leaks the for-sale signal.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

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

Permissioned Seed-Round Matching v1 - GNN representation of a16z Big Ideas 2027 idea M33 (Andrew Lee: "The fundraise becomes a function call").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
