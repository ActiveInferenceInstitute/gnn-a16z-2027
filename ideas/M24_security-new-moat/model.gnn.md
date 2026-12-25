# GNN Model: Trust-Moat Investment Game

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Trust-Moat Investment Game

## ModelAnnotation

A compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat". The decision maker is an enterprise software vendor's CEO or leadership team choosing among relying on obscurity (u0), investing in security hardening (u1), or competing on features (u2). Hidden state s[0..2] tracks the vendor's position: exposed and distrusted (s0), investing in security (s1), or trust moat established (s2), while noisy market and security signals o[0..2] read out a breach or trust loss (o0), hardening visible but unproven (o1), or a trusted protector (o2). The vector C=(-2.4, 0.2, 2.4) ranks a trusted protector above visible but unproven hardening above a breach or trust loss, and D=(0.58, 0.26, 0.16) starts mostly on the exposed state because most systems were historically protected by obscurity. Because customer trust is only inferred indirectly from noisy market signals and attack outcomes, the agent must update its belief about its position and weigh security investment's broad informative hardening against feature competition's pragmatic leverage of an established moat. Relying on obscurity (u0) is a deliberately dominated illustrative status-quo foil; investment and feature competition are exercised on every seed 0-4 and on the seed-0 rollout (u1=7, u2=9). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the security market.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=breach/trust loss, o1=hardening visible, o2=trusted protector
D[3,1,type=float]       # Prior over initial hidden states: s0=exposed/distrusted, s1=investing in security, s2=trust moat established
E[3,type=float]         # Habit prior over actions: u0=rely on obscurity, u1=invest in security hardening, u2=compete on features
s[3,1,type=float]       # Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established
o[3,1,type=int]         # Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector
u[1,type=int]           # Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features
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

# A: noisy readout of vendor trust and security position. Rows are observations o0/o1/o2
# and columns are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with
# 0.70, s1 emits o1 with 0.64, and s2 emits o2 with 0.80; a trusted protector rarely
# reads as a breach (0.06), while exposed/hardening states confuse o0 and o1.
A={
  (0.70, 0.22, 0.06),
  (0.22, 0.64, 0.14),
  (0.08, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (rely on obscurity) erodes trust and drives every previous state toward exposed
#    and distrusted (columns s0=(0.88,0.09,0.03), s1=(0.62,0.28,0.10),
#    s2=(0.54,0.34,0.12)); this is a deliberately dominated status-quo foil.
# u1 (invest in security hardening) spreads outcomes across exposed, investing, and
#    trust-moat positions from every previous state (columns s0=(0.28,0.38,0.34),
#    s1=(0.22,0.40,0.38), s2=(0.16,0.40,0.44)), so security investment and its
#    telemetry are broadly diagnostic about trust progress.
# u2 (compete on features) stalls an exposed vendor in s0 (0.78), distracts a
#    hardening vendor (0.44 s0, 0.44 s1), and leverages an established trust moat
#    with s2=0.69 while still leaking some trust to s1 (0.26) and s0 (0.05).
B={
  ( (0.88, 0.62, 0.54),
    (0.09, 0.28, 0.34),
    (0.03, 0.10, 0.12) ),
  ( (0.28, 0.22, 0.16),
    (0.38, 0.40, 0.40),
    (0.34, 0.38, 0.44) ),
  ( (0.78, 0.44, 0.05),
    (0.18, 0.44, 0.26),
    (0.04, 0.12, 0.69) )
}

# C: log-preferences over observations o0 < o1 < o2 (breach < hardening visible < trusted protector).
C={(-2.4, 0.2, 2.4)}

# D: prior over initial hidden states s0/s1/s2; starts mostly exposed and distrusted,
# before security investment, with smaller mass on investing and an established moat.
D={(0.58, 0.26, 0.16)}

# E: habit prior over actions; mildly favors relying on obscurity and competing on
# features over security investment.
E={(0.40, 0.32, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.4 q(o0 | u) + 0.2 q(o1 | u) + 2.4 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.40, 0.32, 0.28); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.58, 0.26, 0.16):
#   u0: EU = -0.993, IG = 0.155, neg-EFE = -0.838, q(pi = u0) = 0.000
#   u1: EU = +0.282, IG = 0.324, neg-EFE = +0.606, q(pi = u1) = 1.000
#   u2: EU = -0.549, IG = 0.263, neg-EFE = -0.287, q(pi = u2) = 0.000
# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u1 (p = 1.000); s2 -> u2 (p = 0.9998).
# Epistemic reading: security investment u1 is IG-maximal at every pure state
# (0.325 at s0, 0.321 at s1, 0.311 at s2), wins IG on 147/231 simplex-grid beliefs,
# and has the highest mean IG (0.321 versus 0.288 for u2 and 0.187 for u0). At the
# prior D its IG (0.324) also exceeds u2 (0.263) and u0 (0.155), so both the
# pragmatic and epistemic terms favor investment while exposed or hardening.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16
gamma: 16.0

## Footer

Trust-Moat Investment Game v3 - GNN representation of a16z Big Ideas 2027 idea M24 (Joel de la Garza: "Security is the New Moat").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
