# GNN Model: Traction-First Seed Screen

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Traction-First Seed Screen

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the traction-first screening thesis in "Revenue is the new pre-seed", where a seed investor's screening agent chooses how to evaluate a company at the first screen. Hidden state s is the basis of the screening relationship: an unverified proxy match built on name, school, last employer, or warm introduction (s0), verified traction measured from billing, bank, cap table, and product usage (s1), or a traction-backed commitment to a meeting or early check (s2); observations o are noisy readouts of proxy signals only (o0), verified traction numbers (o1), and a traction-backed meeting or check (o2). Actions u are screening on proxies (u0, an illustrative dominated foil), verifying traction numbers (u1), and committing to a meeting or early check (u2). C=(-2.5, 0.6, 2.4) orders o0 < o1 < o2, while D=(0.76, 0.17, 0.07) starts mostly on the unverified proxy state with meaningful uncertainty, reflecting today's name-, school-, employer-, and intro-driven screen. Because a company cannot be measured without reading its systems, the screening agent must infer whether the relationship is proxy-based, traction-verified, or committed: verifying traction is the most informative action and is selected under early uncertainty, committing converts verified traction into a traction-backed meeting, and re-verifying sustains commitment when repeated commitment would erode it. The seed-0 rollout uses verification (u1) nine times and commitment (u2) five times (max share 0.643) as proxy and traction readouts revise belief, while proxy screening (u0) is never EFE-optimal over the belief simplex and stays as the legacy foil. This is an illustrative model, not an empirical forecasting model or an investment model.

## StateSpaceBlock

# Hidden states s: s[0]=unverified proxy match, s[1]=verified traction, s[2]=traction-backed commitment
# Observations o: o[0]=proxy signals only, o[1]=verified traction numbers, o[2]=traction-backed meeting or check
# Actions u: u[0]=screen on proxies (illustrative foil), u[1]=verify traction numbers, u[2]=commit to a meeting or early check
A[3,3,type=float]      # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]    # Transition tensor B[u, s', s]: action u[0..2], next state s'[0..2], previous state s[0..2]
C[3,type=float]        # Log-preference vector over observations o[0..2]
D[3,1,type=float]      # Prior over initial hidden states s[0..2]
E[3,type=float]        # Habit prior over actions u[0..2]
s[3,1,type=float]      # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]        # Observation index over o[0..2]
u[1,type=int]          # Chosen action index over u[0..2]
π[3,type=float]        # Policy over the three actions u[0..2]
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

# A: noisy readout of the screening basis. Columns s0/s1/s2 sum to 1; proxy signals are
# noisy and overlap with traction/commitment (0.58/0.24/0.18), verified traction reads
# sharply as o1 (0.94, with 0.03 in o0 and 0.03 in o2), and traction-backed commitment reads
# as o2 (0.70) with some o1 (0.16) and o0 (0.14) noise.
A={
  (0.58, 0.03, 0.14),
  (0.24, 0.94, 0.16),
  (0.18, 0.03, 0.70)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# Action 0 = screen on proxies: keeps unverified proxy matches in s0 (0.82); from s1 it
# regresses to s0 (0.53) or stays in s1 (0.33); from s2 it regresses to s0 (0.35) or s1
# (0.45) with 0.20 left in s2.
# Action 1 = verify traction numbers: spread, probe-like transitions that move s0 toward
# verified traction (0.50 to s1), keep mass across states from s1 (0.43 s1, 0.42 s2) and
# from s2 (0.62 s1, 0.30 s2); its mixed columns make it the highest-mean-IG action.
# Action 2 = commit to a meeting or early check: stalls from s0 (0.62 back to s0), converts
# verified traction into commitment (0.80 to s2), and repeated commitment without fresh
# verification erodes commitment back toward verified traction (0.67 to s1).
B={
  ( (0.82, 0.53, 0.35),
    (0.10, 0.33, 0.45),
    (0.08, 0.14, 0.20) ),
  ( (0.30, 0.15, 0.08),
    (0.50, 0.43, 0.62),
    (0.20, 0.42, 0.30) ),
  ( (0.62, 0.01, 0.17),
    (0.27, 0.19, 0.67),
    (0.11, 0.80, 0.16) )
}

# C: log preferences that favor traction-backed advancement: o0 < o1 < o2.
C={(-2.5, 0.6, 2.4)}

# D: start with most mass on the unverified proxy state, with meaningful uncertainty.
D={(0.76, 0.17, 0.07)}

# E: habit prior tilted toward proxy and intro screening.
E={(0.62, 0.24, 0.14)}

## Equations

# Generative model for Traction-First Seed Screen:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=unverified proxy match, s1=verified traction, s2=traction-backed commitment},
# o in {o0=proxy signals only, o1=verified traction numbers, o2=traction-backed meeting or check},
# u in {u0=screen on proxies, u1=verify traction numbers, u2=commit to a meeting or early check}.
# A[o, s] = P(o | s) is the noisy readout of screening basis; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.5 q(o0 | u) + 0.6 q(o1 | u) + 2.4 q(o2 | u), with C = (-2.5, 0.6, 2.4).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.62, 0.24, 0.14).
# Worked one-step values at the initial prior D = (0.76, 0.17, 0.07):
#    u0: EU=-0.412, IG=0.215, neg-EFE=-0.197, q(pi)=0.000
#    u1: EU= 0.401, IG=0.398, neg-EFE= 0.799, q(pi)=0.999
#    u2: EU= 0.065, IG=0.344, neg-EFE= 0.409, q(pi)=0.001
# The pragmatic term rewards traction-backed meetings or checks (o2) and verified numbers
# (o1) while penalizing proxy-only signals (o0); the epistemic term rewards outcomes that
# separate proxy, verified-traction, and committed states. Over the 21x21 belief simplex u1
# has the highest mean IG (0.397) and is IG-optimal in 186/231 grid beliefs (u2 41, u0 4);
# at pure s2 u0 has slightly higher IG (0.386 vs 0.374) but is pragmatically dominated. u0 is
# never EFE-optimal anywhere on the simplex (0/231) and is a deliberate legacy foil.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (verify
# traction); at high belief in s1 it selects u2 (commit). On seed 0 the rollout is
# [1,1,1,2,1,1,1,2,1,2,2,1,2,1] (counts [0,9,5], max share 0.643), with switches driven by
# noisy proxy and traction observations rather than fixed cycling.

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

## Footer

Traction-First Seed Screen v3 - GNN representation of a16z Big Ideas 2027 idea M34 (Jacqueline Young: "Revenue is the new pre-seed").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
