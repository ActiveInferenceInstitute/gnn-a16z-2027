# GNN Model: Trust-Moat Investment Game

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Trust-Moat Investment Game

## ModelAnnotation

This is a compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat": the decision maker is an enterprise software vendor's CEO or leadership team allocating effort among security investment, feature competition, and obscurity as AI-enabled attacks make vulnerabilities cheaply exploitable. Hidden states track trust position: s[0] exposed and distrusted, s[1] investing in security with visible but unproven hardening, and s[2] trust moat established as customers rely on the vendor to protect assets and data. Observations are noisy market-and-security signals: o[0] a breach or trust loss, o[1] hardening visible but unproven, and o[2] a trusted protector, where exposed vendors can loudly announce security hardening and investing vendors still suffer occasional incidents. Actions differ in mechanism: u[0] relying on obscurity collapses trust under cheap AI attacks, u[1] investing in security hardening builds a track record and can only reach the trust moat after an investing period, and u[2] competing on features stalls or distracts before trust exists but leverages an established trust moat to grow once customers trust the vendor. C=(-2.5, 0.15, 2.75) ranks a trusted protector above visible but unproven hardening above a breach or trust loss, D=(0.62, 0.24, 0.14) starts mostly exposed because most systems were historically protected by obscurity, E=(0.42, 0.25, 0.33) reflects obscurity and feature bias over security investment, and the intended policy invests while exposed or hardening, then competes on features once the trust moat is established; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the security market.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=breach/trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector; columns s[0]=exposed/distrusted, s[1]=investing in security, s[2]=trust moat established
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features
C[3,type=float]         # Log-preference over o: o[2]=trusted protector best, o[1]=hardening visible next, o[0]=breach/trust loss worst
D[3,1,type=float]       # Prior over s[0]=exposed/distrusted, s[1]=investing in security, s[2]=trust moat established
E[3,type=float]         # Habit prior over u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features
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

# A: noisy readout of vendor trust and security position. Rows are o[0]=breach or
# trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector; columns
# are s[0]=exposed/distrusted, s[1]=investing in security, s[2]=trust moat
# established; every column sums to 1. Asymmetric confusions: exposed s0 vendors
# can announce security marketing that reads as visible hardening o1 0.34 and some
# trust o2 0.14 while breach or trust loss is 0.52; investing s1 still suffers
# occasional incidents o0 0.16 and early trust recognition o2 0.30 with hardening
# visible 0.54; an established moat s2 still faces attempted breaches and scrutiny
# o0 0.06, o1 0.22 while trusted protector dominates 0.72.
A={
  (0.52, 0.16, 0.06),
  (0.34, 0.54, 0.22),
  (0.14, 0.30, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=rely on obscurity (obscurity collapses under cheap AI attack): s0
#   stays exposed 0.78; investing s1 erodes to exposed s0 0.56 (s1 0.34, s2 0.10);
#   established moat s2 erodes to s0/s1/s2 0.40/0.42/0.18.
# Slice u[1]=invest in security hardening (track-record building): cannot skip
#   from exposed to moat; s0 moves to investing s1 0.60 (s0 0.24, s2 0.16); s1
#   converts to trust moat s2 0.64 (s1 0.28, s0 0.08); s2 sustains moat 0.60 with
#   s1 0.32 and s0 0.08 because continuous investment is still required.
# Slice u[2]=compete on features: copyable features stall exposed s0 (s0 0.64,
#   s1 0.24, s2 0.12); distract investing s1 (s1 0.46, s0 0.26, s2 0.28); leverage
#   established trust moat s2 to grow best (s2 0.74, s1 0.20, s0 0.06).
B={
  ( (0.78, 0.56, 0.40),
    (0.14, 0.34, 0.42),
    (0.08, 0.10, 0.18) ),
  ( (0.24, 0.08, 0.08),
    (0.60, 0.28, 0.32),
    (0.16, 0.64, 0.60) ),
  ( (0.64, 0.26, 0.06),
    (0.24, 0.46, 0.20),
    (0.12, 0.28, 0.74) )
}

# C: log-preferences over observations o0 < o1 < o2 (breach < hardening visible < trusted protector).
C={(-2.5, 0.15, 2.75)}

# D: prior over initial hidden states; starts mostly exposed and distrusted before
# security investment, with smaller mass on investing and an established moat.
D={(0.62, 0.24, 0.14)}

# E: habit prior over actions; leans toward relying on obscurity and competing on
# features over security investment.
E={(0.42, 0.25, 0.33)}

## Equations

# Generative model for the trust-moat investment game:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=exposed/distrusted, s[1]=investing in security,
# s[2]=trust moat established to o[0]=breach/trust loss, o[1]=hardening visible but
# unproven, o[2]=trusted protector.
# B[u, s', s] = P(s' | s, u) for u[0]=rely on obscurity, u[1]=invest in security
# hardening, u[2]=compete on features.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.5 q(o0 | u) + 0.15 q(o1 | u) + 2.75 q(o2 | u), with C = (-2.5, 0.15, 2.75).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.42, 0.25, 0.33) and gamma = 16.
# Mechanism reading: pragmatic value rewards a trusted protector; epistemic value
# rewards security investment, whose track record spreads predicted trust across
# exposed, investing, and moat positions and reveals whether hardening converts
# into customer trust. Feature competition leverages an existing moat but distracts
# before trust exists; relying on obscurity erodes trust under cheap AI attacks.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M24.json and the manuscript table; no hand-copied
# numerics are asserted here.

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

Trust-Moat Investment Game v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M24 (Joel de la Garza: "Security is the New Moat").
Redesigned A/B/C/D/E with security-marketing confusions and trust-moat transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
