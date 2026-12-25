# GNN Model: Continuous-Efficacy Defense Stack

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Continuous-Efficacy Defense Stack

## ModelAnnotation

A compact categorical Active Inference model of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy". The decision maker is a CISO or security engineering lead choosing among buying another tool (u0), deploying a defensive swarm to test the stack continuously (u1), or subtracting and narrowing by retiring products and connections (u2). Hidden state s[0..2] tracks the stack's posture: bloated and unproven (s0), continuously tested (s1), or lean and efficacy-proven (s2), while noisy observations o[0..2] read out unproven coverage or expanding exposure (o0), gaps exposed by testing (o1), or efficacy demonstrated with exposure contained (o2). The vector C=(-2.5, 0.0, 2.5) ranks demonstrated efficacy with contained exposure above exposed gaps above unproven coverage, and D=(0.60, 0.26, 0.14) starts mostly on the bloated unproven stack left by legacy procurement. Because whether products actually stop attacks and contain damage is only indirectly measured through continuous testing, the agent must infer stack posture and trade the swarm's broad, informative probing against subtraction's pragmatic conversion of a tested stack into a lean proven one. Buying another tool (u0) is a deliberately dominated legacy-procurement foil; both testing and subtraction are exercised on every seed 0-4 and on the seed-0 rollout (u1=7, u2=5). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the cyber stack in 2027.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=unproven/exposed, o1=gaps exposed, o2=efficacy demonstrated
D[3,1,type=float]       # Prior over initial hidden states: s0=bloated unproven, s1=continuously tested, s2=lean efficacy-proven
E[3,type=float]         # Habit prior over actions: u0=buy another tool, u1=deploy defensive swarm to test, u2=subtract and narrow
s[3,1,type=float]       # Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven
o[3,1,type=int]         # Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained
u[1,type=int]           # Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm to test, u[2]=subtract and narrow
π[3,type=float]         # Policy over the three actions (u0, u1, u2)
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

# A: noisy readout of stack efficacy and exposure. Rows are observations o0/o1/o2 and
# columns are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with 0.72,
# s1 emits o1 with 0.72, and s2 emits o2 with 0.72; false o0 from a tested stack is
# rare (0.04) while o1/o2 confusion is moderate (0.18-0.24).
A={
  (0.72, 0.04, 0.10),
  (0.20, 0.72, 0.18),
  (0.08, 0.24, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (buy another tool) bloats the stack, keeps an unproven stack unproven (0.84),
#    and degrades tested and lean stacks back to unproven coverage (columns s1 and s2
#    put 0.48 and 0.58 on s0); this is a deliberately dominated legacy-procurement foil.
# u1 (deploy defensive swarm to test) spreads continuously probed outcomes across all
#    three postures (columns s0=(0.28,0.40,0.32), s1=(0.22,0.42,0.36),
#    s2=(0.26,0.46,0.28)), so testing gives broad diagnostic feedback and can also
#    re-expose gaps in a previously lean stack.
# u2 (subtract and narrow) modestly improves a bloated stack without testing it
#    (column s0=(0.42,0.40,0.18)), converts a continuously tested stack into a lean
#    efficacy-proven one with probability 0.76, and over-subtracts a lean stack
#    (column s2=(0.46,0.38,0.16)), re-exposing gaps and unproven coverage.
B={
  ( (0.84, 0.48, 0.58),
    (0.13, 0.41, 0.30),
    (0.03, 0.11, 0.12) ),
  ( (0.28, 0.22, 0.26),
    (0.40, 0.42, 0.46),
    (0.32, 0.36, 0.28) ),
  ( (0.42, 0.06, 0.46),
    (0.40, 0.18, 0.38),
    (0.18, 0.76, 0.16) )
}

# C: log-preferences over observations o0 < o1 < o2 (unproven coverage < gaps exposed < demonstrated efficacy).
C={(-2.5, 0.0, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly on the bloated unproven
# stack of legacy procurement with smaller shares on testing and proven efficacy.
D={(0.60, 0.26, 0.14)}

# E: habit prior over actions; mildly favors buying another tool to demonstrate
# coverage over deploying a swarm or subtracting.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.5 q(o0 | u) + 0.0 q(o1 | u) + 2.5 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.40, 0.34, 0.26); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.60, 0.26, 0.14):
#   u0: EU = -0.924, IG = 0.243, neg-EFE = -0.682, q(pi = u0) = 0.000
#   u1: EU = +0.292, IG = 0.331, neg-EFE = +0.623, q(pi = u1) = 0.913
#   u2: EU = +0.147, IG = 0.345, neg-EFE = +0.493, q(pi = u2) = 0.087
# Pure-state policy: s0 -> u1 (p = 0.999); s1 -> u2 (p = 1.000); s2 -> u1 (p = 1.000).
# Epistemic reading: u1 has the highest mean IG over the 21x21 simplex grid (0.328
# versus 0.324 for u2 and 0.276 for u0), reflecting its spread of outcomes across
# postures. IG differences at pure states are small (within 0.01; u2 edges u1 on
# pure s0 and s2, u0 edges u1 on s1), and u2 wins more grid points by narrow
# margins (160 vs 63 for u1, 8 for u0). At the prior u2 has slightly higher IG
# (0.345 vs 0.331) but much lower expected utility, so u1 wins on the combined score.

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
gamma: 16.0

## Footer

Continuous-Efficacy Defense Stack v3 - GNN representation of a16z Big Ideas 2027 idea M22 (Stephenie Zhang: "The cyber stack (finally) gets rebuilt for efficacy").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
