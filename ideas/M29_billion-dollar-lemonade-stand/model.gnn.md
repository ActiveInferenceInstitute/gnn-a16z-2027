# GNN Model: AI-Native Student Venture Launch

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

AI-Native Student Venture Launch

## ModelAnnotation

This venture model captures the student-entrepreneurship thesis in "The billion $ lemonade stand". A young AI-native founder chooses how to pursue and scale a venture whose attraction state is hidden: a passion experiment before market pull (s[0]), a niche product launched and serving an engaged audience (s[1]), or a global breakout business (s[2]). Observations are tiny lemonade-stand traction (o[0]), niche traction (o[1]), or breakout traction (o[2]), with C = (-2.0, 0.5, 2.4) ranking breakout above niche above local lemonade-stand traction. The actions are build a small lemonade stand (u[0]), launch a niche passion product with the agent fleet (u[1]), and scale the niche product globally (u[2]); u[0] is an illustrative baseline foil that keeps the venture local and never reaches niche or breakout traction, while u[1] launches a niche and sustains breakout through adjacent launches and u[2] scales a launched niche into breakout. The prior D = (0.60, 0.24, 0.16) starts mostly in the passion-experiment state with agents ready to launch, and the founder must infer traction because local sales, niche adoption, and breakout signals are noisy and overlap. The designed policy launches a niche product when only a passion experiment is believed, scales globally when niche traction is credible, and keeps launching adjacent niches once breakout is believed; the small lemonade stand achieves zero neg-EFE optima over the 231-point grid and zero seed-0 picks. Numbers are illustrative, not a forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction; cols s[0]=passion experiment, s[1]=niche product launched, s[2]=global breakout business
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=build a small lemonade stand (illustrative foil), u[1]=launch a niche passion product, u[2]=scale the niche product globally; rows s'[0..2], cols s[0..2]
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

# A: noisy likelihood P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=passion experiment, s[1]=niche product launched,
# s[2]=global breakout business.
# Observations: o[0]=lemonade-stand traction, o[1]=niche traction,
# o[2]=breakout traction.
A={
  (0.66, 0.16, 0.04),
  (0.28, 0.62, 0.24),
  (0.06, 0.22, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=build a small lemonade stand (deliberate illustrative foil): keeps
# a passion experiment local (s0->s0 = 0.74), dilutes a launched niche
# (s1->s0 = 0.42, s1->s1 = 0.44), and shrinks a breakout back toward local or
# niche scale (s2->s0 = 0.34, s2->s1 = 0.42, s2->s2 = 0.24).
# Action u[1]=launch a niche passion product: moves a passion experiment into a
# launched niche (s0->s1 = 0.62), partially sustains a launched niche while
# splitting attention (s1->s1 = 0.46, s1->s0 = 0.30, s1->s2 = 0.24), and
# sustains breakout through adjacent niche launches (s2->s2 = 0.54).
# Action u[2]=scale the niche product globally: stalls from a passion experiment
# (s0->s0 = 0.62), moves a launched niche into global breakout
# (s1->s2 = 0.60), and is less sustaining than adjacent launches once already
# global (s2->s1 = 0.40, s2->s2 = 0.44, s2->s0 = 0.16).
B={
  ( (0.74, 0.42, 0.34),
    (0.18, 0.44, 0.42),
    (0.08, 0.14, 0.24) ),
  ( (0.22, 0.30, 0.12),
    (0.62, 0.46, 0.34),
    (0.16, 0.24, 0.54) ),
  ( (0.62, 0.14, 0.16),
    (0.26, 0.26, 0.40),
    (0.12, 0.60, 0.44) )
}

# C: log preferences favor breakout traction: o[0] lemonade-stand < o[1] niche
# traction < o[2] breakout traction.
C={(-2.0, 0.5, 2.4)}

# D: start mostly in the passion-experiment state (0.60), with 0.24 already
# niche-launched and 0.16 in breakout.
D={(0.60, 0.24, 0.16)}

# E: habit prior leans toward launching a niche product with the agent fleet.
E={(0.40, 0.34, 0.26)}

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
# Pragmatic value with C = (-2.0, 0.5, 2.4) substituted:
#   EU(u) = -2.0 q(o0|u) + 0.5 q(o1|u) + 2.4 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.40, 0.34, 0.26):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[1]=niche traction and
# q(s)=(0.473, 0.419, 0.108):
#   u0 small stand: EU=-0.203, IG=0.220, neg-EFE=0.017, q(pi)=~0.000
#   u1 launch:      EU= 0.434, IG=0.226, neg-EFE=0.660, q(pi)=0.471
#   u2 scale:       EU= 0.389, IG=0.295, neg-EFE=0.684, q(pi)=0.529
# Across a 21x21 belief-simplex grid, u0 is neg-EFE-optimal on 0/231 points
# (IG-maximal on 16/231), u1 launch on 127/231 (IG-maximal on 25/231), and
# u2 scale on 104/231 (IG-maximal on 190/231, mean IG 0.269 vs 0.233 for
# launch and 0.231 for the small stand). Scaling is the broadest information
# probe; launching is primarily pragmatic from a passion experiment and for
# sustaining breakout.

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

AI-Native Student Venture Launch v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M29 (Jonathan Lai: "The billion $ lemonade stand").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
