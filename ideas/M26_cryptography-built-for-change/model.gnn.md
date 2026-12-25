# GNN Model: Crypto-Agility Upgrade Planner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Crypto-Agility Upgrade Planner

## ModelAnnotation

This planning model represents the cryptography-for-change thesis in "Cryptography gets built for change". A cryptography platform owner chooses how to harden a deployed system whose posture is hidden: rigid assumption-bound design (s[0]), hardened but not agile (s[1]), or agile and resilient with flexible hardware (s[2]). Noisy signals are an assumption under stress (o[0]), a hedge absorbing pressure (o[1]), or an upgrade absorbed cleanly (o[2]), with C = (-2.2, 0.4, 2.2) ranking clean absorption above a holding hedge above stress. The actions are widen security margins (u[0]), layer defense in depth (u[1]), and build algorithm agility and flexible hardware (u[2]); margins harden a rigid design, layering moves a hardened design toward resilience without the fallback risk of a hardware migration, and agility sustains the agile design once the disruptive migration is complete. The prior D = (0.56, 0.24, 0.20) starts mostly in the rigid design left alone for decades, and the owner must infer posture because stress can appear even in a hardened design while a clean upgrade is only weakly visible from a hedge. The designed policy widens margins when rigid, layers defenses when hardened (avoiding risky hardware migration from a partially hardened state), and builds or sustains agility and flexible hardware when agile; it is a qualitative 3x3x3 illustration, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=assumption under stress, o[1]=hedge absorbing pressure, o[2]=upgrade absorbed cleanly; cols s[0]=rigid design, s[1]=hardened not agile, s[2]=agile and resilient
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=widen margins, u[1]=layer defense in depth, u[2]=build agility and flexible hardware; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=assumption under stress, o[1]=hedge absorbing, o[2]=clean upgrade
D[3,1,type=float]       # Prior over hidden states s[0]=rigid design, s[1]=hardened not agile, s[2]=agile and resilient
E[3,type=float]         # Habit prior over actions u[0]=widen margins, u[1]=layer defense in depth, u[2]=build agility and flexible hardware
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=stress, o[1]=hedge absorbing, o[2]=clean upgrade
u[1,type=int]           # Chosen action index u[0]=widen margins, u[1]=layer defense in depth, u[2]=build agility and flexible hardware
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
# Hidden states: s[0]=rigid assumption-bound design, s[1]=hardened but not agile,
# s[2]=agile and resilient design with flexible hardware.
# Observations: o[0]=assumption under stress, o[1]=hedge absorbing pressure,
# o[2]=upgrade absorbed cleanly.
A={
  (0.66, 0.24, 0.08),
  (0.26, 0.62, 0.22),
  (0.08, 0.14, 0.70)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=widen security margins: hardens a rigid design
# (s0->s1 = 0.78), sustains a hardened design (s1->s1 = 0.66), and is a poor
# fit for an agile design (s2->s1 = 0.48, s2->s0 = 0.30).
# Action u[1]=layer defense in depth: mostly stalls from rigid
# (s0->s0 = 0.58), moves hardened designs toward agile resilience via layered
# protection (s1->s2 = 0.54, s1->s0 = 0.14), and is less sustaining than pure
# agility once agile (s2->s1 = 0.50, s2->s2 = 0.30).
# Action u[2]=build agility and flexible hardware: slow from rigid
# (s0->s0 = 0.66), carries hardware-migration disruption risk from hardened
# (s1->s0 = 0.40, s1->s2 = 0.40, s1->s1 = 0.20), and sustains an agile design
# (s2->s2 = 0.58).
B={
  ( (0.14, 0.18, 0.30),
    (0.78, 0.66, 0.48),
    (0.08, 0.16, 0.22) ),
  ( (0.58, 0.14, 0.20),
    (0.32, 0.32, 0.50),
    (0.10, 0.54, 0.30) ),
  ( (0.66, 0.40, 0.18),
    (0.22, 0.20, 0.24),
    (0.12, 0.40, 0.58) )
}

# C: log preferences favor cleanly absorbed changes: o[0] stress < o[1] hedge
# absorbing < o[2] clean upgrade.
C={(-2.2, 0.4, 2.2)}

# D: start mostly in the rigid assumption-bound design (0.56), with 0.24
# hardened and 0.20 agile.
D={(0.56, 0.24, 0.20)}

# E: mild habit prior leaning slightly toward widening margins.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=assumption under stress, o[1]=hedge absorbing pressure, o[2]=clean
# upgrade, for s[0]=rigid design, s[1]=hardened not agile, s[2]=agile design.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.2, 0.4, 2.2) substituted:
#   EU(u) = -2.2 q(o0|u) + 0.4 q(o1|u) + 2.2 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.36, 0.34, 0.30):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[1]=hedge absorbing pressure and
# q(s)=(0.430, 0.440, 0.130):
#   u0 margins:  EU= 0.004, IG=0.149, neg-EFE=0.153, q(pi)=0.056
#   u1 layering: EU= 0.078, IG=0.251, neg-EFE=0.330, q(pi)=0.908
#   u2 agility:  EU=-0.121, IG=0.256, neg-EFE=0.136, q(pi)=0.036
# Across a 21x21 belief-simplex grid, u0 margins is neg-EFE-optimal on 43/231
# points (IG-maximal on 0/231), u1 layering on 102/231 (IG-maximal on 21/231),
# and u2 agility on 86/231 (IG-maximal on 210/231, mean IG 0.255 vs 0.234 for
# layering and 0.165 for margins).

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=14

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
num_timesteps: 14
gamma: 16.0

## Footer

Crypto-Agility Upgrade Planner v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M26 (Ittai Abraham, Justin Thaler: "Cryptography gets built for change").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
