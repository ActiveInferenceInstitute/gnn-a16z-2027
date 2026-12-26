# GNN Model: Crypto-Agility Upgrade Planner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Crypto-Agility Upgrade Planner

## ModelAnnotation

This planning model represents the cryptography-for-change thesis in "Cryptography gets built for change". A cryptography platform owner chooses how to harden a deployed system whose hidden posture is a rigid assumption-bound design (s[0]), a hardened but not agile design (s[1]), or an agile and resilient design with flexible hardware (s[2]). Observations are an assumption under stress (o[0]), a hedge absorbing pressure (o[1]), and a cleanly absorbed upgrade (o[2]); rigid systems can falsely read as hedged in normal operation, hardened software layers can absorb an upgrade while fixed hardware remains rigid, and redundant agile layers can still show hedge-like signals. With C = (-2.4, 0.5, 2.4), clean absorption above hedge above stress, the actions are widen security margins (u[0]), layer defense in depth (u[1]), and build algorithm agility and flexible hardware (u[2]); widening margins hardens rigid designs but can ossify agile ones, layering bridges hardened designs toward resilience, and hardware agility carries migration disruption and is the sustainer once agile. The prior D = (0.64, 0.24, 0.12) starts mostly in the rigid design left alone for decades, and the habit prior E = (0.52, 0.28, 0.20) leans toward widening margins; this is a qualitative 3x3x3 illustration, not an empirical forecast.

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

# A: asymmetric P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=rigid assumption-bound design, s[1]=hardened but not agile,
# s[2]=agile and resilient design with flexible hardware.
# Observations: o[0]=assumption under stress, o[1]=hedge absorbing pressure,
# o[2]=upgrade absorbed cleanly.
# Confusions: an untested rigid design can look hedged (o[1]|s0 = 0.25) and
# even pass shallow checks (o[2]|s0 = 0.05); a hardened but rigid system can
# absorb a software-only upgrade (o[2]|s1 = 0.14) while still stressing under a
# better attack (o[0]|s1 = 0.26); redundant agile layers can read as hedging
# (o[1]|s2 = 0.12).
A={
  (0.70, 0.26, 0.04),
  (0.25, 0.60, 0.12),
  (0.05, 0.14, 0.84)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=widen security margins: hardens a rigid design cheaply
# (s0->s1 = 0.80, s0->s0 = 0.14), sustains a hardened design but cannot create
# agility (s1->s1 = 0.76, s1->s2 = 0.08), and over-tightening margins ossifies
# an agile system (s2->s2 = 0.48, s2->s1 = 0.36, s2->s0 = 0.16).
# Action u[1]=layer defense in depth: complex to bolt onto a rigid design
# without margins (s0->s0 = 0.58, s0->s1 = 0.26, s0->s2 = 0.16), bridges a
# hardened design into layered resilience (s1->s2 = 0.56, s1->s1 = 0.36), and
# adds complexity without the full agility benefit once agile
# (s2->s2 = 0.50, s2->s1 = 0.34, s2->s0 = 0.16).
# Action u[2]=build agility and flexible hardware: slow and disruptive from a
# rigid design (s0->s0 = 0.60, s0->s1 = 0.26, s0->s2 = 0.14); migrating from a
# partially hardened design risks knocking back to rigid (s1->s0 = 0.36,
# s1->s1 = 0.28, s1->s2 = 0.36); sustains an agile posture
# (s2->s2 = 0.66, s2->s1 = 0.22, s2->s0 = 0.12).
B={
  ( (0.14, 0.16, 0.16),
    (0.80, 0.76, 0.36),
    (0.06, 0.08, 0.48) ),
  ( (0.58, 0.08, 0.16),
    (0.26, 0.36, 0.34),
    (0.16, 0.56, 0.50) ),
  ( (0.60, 0.36, 0.12),
    (0.26, 0.28, 0.22),
    (0.14, 0.36, 0.66) )
}

# C: log preferences favor cleanly absorbed changes: o[0] stress < o[1] hedge
# absorbing < o[2] clean upgrade.
C={(-2.4, 0.5, 2.4)}

# D: start mostly in the rigid assumption-bound design (0.64), with 0.24
# hardened and 0.12 agile.
D={(0.64, 0.24, 0.12)}

# E: habit prior leans toward widening margins as the familiar incremental step.
E={(0.52, 0.28, 0.20)}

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
# Pragmatic value with C = (-2.4, 0.5, 2.4) substituted:
#   EU(u) = -2.4 q(o0|u) + 0.5 q(o1|u) + 2.4 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.52, 0.28, 0.20):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: margins are the low-risk first hardening step from rigid but
# ossify agile designs; layering is the safer bridge from hardened to agile;
# hardware agility is slow from rigid, disruption-prone from partially hardened
# designs, and the sustaining move once algorithms and hardware are replaceable.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M26.json
# and the manuscript table.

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

Crypto-Agility Upgrade Planner v1.3 (v4 model redesign) - GNN representation of a16z Big Ideas 2027 idea M26 (Ittai Abraham, Justin Thaler: "Cryptography gets built for change").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
