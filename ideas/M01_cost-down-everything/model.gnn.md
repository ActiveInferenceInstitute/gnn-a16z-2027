# GNN Model: Cost-Down Learning Curve

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Cost-Down Learning Curve

## ModelAnnotation

A hardware program lead decides at each step whether to pilot a small batch (u0), commit production volume (u1), or verticalize and automate (u2) to drive unit cost down. The hidden state s is the program's position on the cost-down learning curve: s0 early and expensive with an unproven learning rate, s1 learning rate proven and volume scaling, s2 mature low-cost equilibrium. Observations o are noisy cost-trajectory readouts: o0 high cost pressure, o1 emerging cost decline, o2 scaled low-cost equilibrium; the stage itself is never observed, so the lead must infer whether a cost decline is real before spending capital. C prefers o2 to o1 to o0, so pragmatic value rewards lower unit cost, while expected state information gain rewards actions whose outcome distinguishes the stages, which is why piloting stays attractive while the learning rate is still uncertain. B encodes the essay's asymmetry: a pilot from s0 usually proves the learning rate and carries the program into volume scaling, whereas committing volume or automating before that proof mostly locks the program into its current expensive configuration; once scaling, committing volume and verticalizing both move toward maturity. At maturity the three levers sit within a small expected-free-energy margin, so the policy stays soft there rather than freezing on a single action. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical cost model or a forecast for any hardware category.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=early/expensive, s[1]=scaling, s[2]=mature low cost
s_prime[3,1,type=float] # Predicted next-state belief over the same three stages
o[3,1,type=int]         # Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium
u[1,type=int]           # Action: u[0]=pilot, u[1]=commit volume, u[2]=verticalize/automate
π[3,type=float]         # Policy over u[0..2]
G[π,type=float]         # Expected free energy per policy
t[1,type=int]           # Discrete time step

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

# A: noisy readout of the learning-curve stage; rows are observations,
# columns are hidden states, and every column sums to 1.
# Rows: o[0]=high cost pressure, o[1]=emerging cost decline, o[2]=low-cost equilibrium.
# Columns: s[0]=early and expensive, s[1]=learning rate proven and scaling, s[2]=mature low cost.
A={
  (0.78, 0.11, 0.11),
  (0.11, 0.78, 0.11),
  (0.11, 0.11, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = pilot a small batch: proves the learning rate cheaply, so from s0
#   the program usually advances into scaling, and at scale a pilot adds little.
# Action u[1] = commit volume: premature from s0 (capital is stranded in an
#   unproven, expensive configuration), effective once scaling has begun.
# Action u[2] = verticalize and automate: premature from s0 for the same reason,
#   and from s1 it only partially consolidates the cost base.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.24, 0.26, 0.04),
    (0.71, 0.19, 0.13),
    (0.05, 0.55, 0.83) ),
  ( (0.89, 0.05, 0.06),
    (0.09, 0.36, 0.15),
    (0.02, 0.59, 0.79) ),
  ( (0.86, 0.15, 0.03),
    (0.12, 0.46, 0.11),
    (0.02, 0.39, 0.86) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# high cost pressure is least preferred, low-cost equilibrium most preferred.
C={(-1.28, 0.02, 1.01)}

# D: the program starts near the early, expensive stage with meaningful
# remaining uncertainty about whether its learning rate is already proven.
D={(0.79, 0.16, 0.05)}

# E: mild habit prior, slightly tilted toward the cheap pilot.
E={(0.36, 0.36, 0.28)}

## Equations

# Generative model over the cost-down program:
#   s_t in {s0 early/expensive, s1 proven and scaling, s2 mature low cost}
#   o_t in {o0 high cost pressure, o1 emerging decline, o2 low-cost equilibrium}
#   u_t in {u0 pilot, u1 commit volume, u2 verticalize/automate}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s); q(o | u) = A q(s').
#    q(o0|u) is the predicted cost-pressure probability under action u.
#
# 2. Bayesian belief update after observing o_t having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ),
#    so a surprising o0 after a pilot revises the belief back toward s0 and
#    suppresses further volume commitment until the decline is re-confirmed.
#
# 3. Pragmatic term, expected utility of lower unit cost:
#    EU(u) = sum_o q(o | u) C[o] = -1.28 q(o0|u) + 0.02 q(o1|u) + 1.01 q(o2|u).
#
# 4. Epistemic term, expected state information gain about the learning stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    IG is largest for actions whose outcome is still uncertain between stages,
#    which is exactly the pilot while the learning rate is unproven.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u).  Policy posterior with precision gamma = 16:
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ), and u_t ~ q(pi).
#
# Reading: pilot while s0 is plausible because it both proves the learning rate
# (epistemic) and is the only action that reliably leaves s0; commit volume once
# s1 dominates the belief; at s2 the three levers are near-tied, so consolidation
# is preferred only softly and the policy keeps sampling the other levers.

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

Cost-Down Learning Curve v2 - GNN representation of a16z Big Ideas 2027 idea M01 (Jess Leão, American Dynamism: "Cost down everything").
v2 Active Inference refinement: state-contingent pilot/commit/verticalize policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical cost model or forecast.

## Signature

pending
