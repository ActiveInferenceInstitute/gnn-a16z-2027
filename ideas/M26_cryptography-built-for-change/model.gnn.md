# GNN Model: Crypto-Agility Upgrade Planner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Crypto-Agility Upgrade Planner

## ModelAnnotation

A compact categorical Active Inference model of the cryptography-for-change thesis in "Cryptography gets built for change". The decision maker is a cryptography platform owner or security architect deciding how to harden a deployed cryptographic system whose true posture is only partially visible. Hidden state s tracks the design posture: a rigid assumption-bound design (s[0]), a hardened but not agile design (s[1]), and an agile, layered, resilient design with flexible hardware (s[2]). Observations o are noisy readouts of assumption risk: an assumption under stress (o[0]), a hedge absorbing pressure (o[1]), and an upgrade absorbed cleanly (o[2]). Actions u are widen security margins (u[0]), layer defense in depth (u[1]), and build algorithm agility and flexible hardware (u[2]). The preference vector C ranks cleanly absorbed upgrades above hedges holding and above assumptions under stress (o[0] < o[1] < o[2]), while the prior D starts mostly in the rigid design that was chosen once and left alone for decades. Inference is needed because stress, hedge absorption, and clean absorption are noisy signals of whether margins, layering, or agility are actually in place. The designed adaptive policy widens margins first, invests in algorithm agility and flexible hardware once hardened, and sustains layered defense in depth once the system is agile so that a weakened assumption becomes a scheduled upgrade. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action, next state, previous state
C[3,type=float]         # Log-preference over o[0]=assumption under stress, o[1]=hedge absorbing, o[2]=clean upgrade
D[3,1,type=float]       # Prior over s[0]=rigid design, s[1]=hardened not agile, s[2]=agile and resilient
E[3,type=float]         # Habit prior over u[0]=widen margins, u[1]=layer defense in depth, u[2]=build agility and flexible hardware
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0..2]
u[1,type=int]           # Chosen action index u[0..2]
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

# A: noisy readout of assumption risk and design posture; columns are P(o|s)
# and sum to 1.
# Hidden states: s[0]=rigid assumption-bound design, s[1]=hardened but not agile,
# s[2]=agile and resilient design with flexible hardware.
# Observations: o[0]=assumption under stress, o[1]=hedge absorbing pressure,
# o[2]=upgrade absorbed cleanly.
A={
  (0.78, 0.10, 0.08),
  (0.14, 0.70, 0.16),
  (0.08, 0.20, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=widen security margins: hardens a rigid design into the hardened
# state, but adding margins alone does not create replaceable algorithms.
# Action u[1]=layer defense in depth: moves hardened designs toward resilience and
# sustains layered protection once agile, where repeated layering keeps upgrades
# absorbed cleanly.
# Action u[2]=build agility and flexible hardware: the key move from hardened to
# agile; slow from a rigid design and less sustaining than layering once agile.
B={
  ( (0.12, 0.06, 0.08),
    (0.80, 0.84, 0.22),
    (0.08, 0.10, 0.70) ),
  ( (0.40, 0.08, 0.03),
    (0.44, 0.42, 0.11),
    (0.16, 0.50, 0.86) ),
  ( (0.52, 0.05, 0.05),
    (0.34, 0.15, 0.23),
    (0.14, 0.80, 0.72) )
}

# C: log preferences favor cleanly absorbed upgrades: o[0] stress < o[1] hedge
# absorbing < o[2] clean upgrade.
C={(-2.2, 0.3, 2.4)}

# D: start mostly in the rigid assumption-bound design left alone for decades.
D={(0.62, 0.24, 0.14)}

# E: habit prior leans toward widening margins on the current design.
E={(0.40, 0.30, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=assumption under stress, o[1]=hedge absorbing pressure,
# o[2]=upgrade absorbed cleanly, and s[0]=rigid design, s[1]=hardened but not agile,
# s[2]=agile and resilient design.
# Prediction: q(s') = B[u] q(s) for u in {widen margins, layer defense in depth,
# build agility and flexible hardware}; q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of observed assumption risk):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about design posture s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Widening margins is pragmatic in the rigid state,
# building agility is pragmatic in the hardened state, and layering is pragmatic in
# the agile state; IG rewards moves that clarify which posture the system is in.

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

Crypto-Agility Upgrade Planner v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M26 (Ittai Abraham, Justin Thaler: "Cryptography gets built for change").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
