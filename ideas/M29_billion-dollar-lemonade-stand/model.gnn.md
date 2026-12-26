# GNN Model: AI-Native Student Venture Launch

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

AI-Native Student Venture Launch

## ModelAnnotation

This venture model captures the student-entrepreneurship thesis in "The billion $ lemonade stand". A young AI-native founder chooses how to pursue and scale a venture whose attraction state is hidden: a passion experiment before market pull (s[0]), a niche product launched and serving an engaged audience (s[1]), or a global breakout business (s[2]). Observations are tiny lemonade-stand traction (o[0]), niche traction (o[1]), and breakout traction (o[2]); friends-and-family enthusiasm can masquerade as niche traction, niche-community spillover can look like breakout traction, and a breakout leaves a visible niche core. With C = (-2.0, 0.6, 2.6), breakout above niche above local lemonade-stand traction, the actions are build a small lemonade stand (u[0]), launch a niche passion product with the agent fleet (u[1]), and scale the niche product globally (u[2]); a niche launch moves a passion experiment to a launched niche, scaling converts a launched niche into breakout, premature scaling from a passion experiment burns focus, and keeping a community-rooted small stand sustains an already global breakout while over-scaling can fragment it. The prior D = (0.62, 0.24, 0.14) starts mostly in the passion-experiment state with agents ready to launch, and the habit prior E = (0.46, 0.36, 0.18) reflects a student founder's familiarity with small local stands; numbers are illustrative, not a forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction; cols s[0]=passion experiment, s[1]=niche product launched, s[2]=global breakout business
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=build a small lemonade stand, u[1]=launch a niche passion product, u[2]=scale the niche product globally; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction
D[3,1,type=float]       # Prior over hidden states s[0]=passion experiment, s[1]=niche product launched, s[2]=global breakout business
E[3,type=float]         # Habit prior over actions u[0]=small lemonade stand, u[1]=launch niche passion product, u[2]=scale niche product globally
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction
u[1,type=int]           # Chosen action index u[0]=small lemonade stand, u[1]=launch niche product, u[2]=scale globally
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: asymmetric P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=passion experiment, s[1]=niche product launched,
# s[2]=global breakout business.
# Observations: o[0]=lemonade-stand traction, o[1]=niche traction,
# o[2]=breakout traction.
# Confusions: friends-and-family enthusiasm in a passion experiment can look
# like niche traction (o[1]|s0 = 0.26) and a one-off viral post like breakout
# (o[2]|s0 = 0.08); a launched niche can still show tiny local traction
# (o[0]|s1 = 0.18) and adjacent-community spillover can mimic breakout
# (o[2]|s1 = 0.20); a global breakout retains a niche core
# (o[1]|s2 = 0.16).
A={
  (0.66, 0.18, 0.02),
  (0.26, 0.62, 0.16),
  (0.08, 0.20, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=build a small lemonade stand (community-rooted local build):
# mostly keeps a passion experiment local (s0->s0 = 0.70, s0->s1 = 0.22), dilutes
# a launched niche back toward local focus (s1->s0 = 0.30, s1->s1 = 0.54,
# s1->s2 = 0.16), but preserving the community core sustains a breakout rather
# than over-scaling it (s2->s2 = 0.66, s2->s1 = 0.22, s2->s0 = 0.12).
# Action u[1]=launch a niche passion product with the agent fleet: converts a
# passion experiment into a launched niche (s0->s1 = 0.60, s0->s0 = 0.24,
# s0->s2 = 0.16); on a launched niche it partially sustains and expands
# organically (s1->s1 = 0.46, s1->s2 = 0.44, s1->s0 = 0.10); on a breakout it
# launches adjacent niches while fragmenting focus (s2->s2 = 0.48,
# s2->s1 = 0.42, s2->s0 = 0.10).
# Action u[2]=scale the niche product globally: premature scaling from a
# passion experiment stalls and burns focus (s0->s0 = 0.62, s0->s1 = 0.26,
# s0->s2 = 0.12); on a launched niche it is the conversion move
# (s1->s2 = 0.68, s1->s1 = 0.22, s1->s0 = 0.10); over-scaling a breakout
# fragments operations and slips toward niche scale (s2->s1 = 0.50,
# s2->s2 = 0.34, s2->s0 = 0.16).
B={
  ( (0.70, 0.30, 0.12),
    (0.22, 0.54, 0.22),
    (0.08, 0.16, 0.66) ),
  ( (0.24, 0.10, 0.10),
    (0.60, 0.46, 0.42),
    (0.16, 0.44, 0.48) ),
  ( (0.62, 0.10, 0.16),
    (0.26, 0.22, 0.50),
    (0.12, 0.68, 0.34) )
}

# C: log preferences favor breakout traction: o[0] lemonade-stand < o[1] niche
# traction < o[2] breakout traction.
C={(-2.0, 0.6, 2.6)}

# D: start mostly in the passion-experiment state (0.62), with 0.24 already
# niche-launched and 0.14 in breakout.
D={(0.62, 0.24, 0.14)}

# E: habit prior leans toward launching a niche passion product with the agent
# fleet, with a legacy lean toward a small local stand.
E={(0.46, 0.36, 0.18)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction, for
# s[0]=passion experiment, s[1]=niche product launched, s[2]=global breakout.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.0, 0.6, 2.6) substituted:
#   EU(u) = -2.0 q(o0|u) + 0.6 q(o1|u) + 2.6 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.46, 0.36, 0.18):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: niche launches convert a passion experiment into a launched niche,
# scaling converts a launched niche into global breakout but stalls if premature
# and fragments an existing breakout, and keeping a community-rooted small
# lemonade stand sustains a breakout while diluting earlier-stage ventures.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M29.json
# and the manuscript table.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=18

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
num_timesteps: 18
gamma: 16.0

## Footer

AI-Native Student Venture Launch v1.3 (v4 model redesign) - GNN representation of a16z Big Ideas 2027 idea M29 (Jonathan Lai: "The billion $ lemonade stand").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
