# GNN Model: Traction-First Seed Screen

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Traction-First Seed Screen

## ModelAnnotation

A compact illustrative categorical Active Inference model of the traction-first screening thesis in "Revenue is the new pre-seed", where the decision maker is a seed investor's screening agent choosing how to evaluate a company at the first screen. Hidden state s tracks the basis of the screening relationship: an unverified proxy match built on name, school, last employer, or warm introduction (s0), verified traction measured from billing, bank, cap table, and product usage (s1), or a traction-backed commitment to a meeting or early check (s2). Observations o are noisy readouts of what the screen sees: proxy signals only (o0), verified traction numbers (o1), and a traction-backed meeting or check (o2). Actions u are screen on proxies (u0), verify traction numbers (u1), and commit to a meeting or early check (u2). C=(-2.5, 0.6, 2.4) orders o0 < o1 < o2, and D=(0.76, 0.17, 0.07) starts with most mass on the unverified proxy state with meaningful uncertainty, reflecting today's name-, school-, employer-, and intro-driven seed screen. Because a company cannot be directly measured without reading its systems, the screening agent must infer whether the basis of the relationship is proxy, verified traction, or commitment and act accordingly: verify numbers to escape proxies, commit once traction is verified, and keep verifying to sustain the commitment. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecasting model or an investment model.

## StateSpaceBlock

# Hidden states s: s[0]=unverified proxy match, s[1]=verified traction, s[2]=traction-backed commitment
# Observations o: o[0]=proxy signals only, o[1]=verified traction numbers, o[2]=traction-backed meeting or check
# Actions u: u[0]=screen on proxies, u[1]=verify traction numbers, u[2]=commit to a meeting or early check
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

# A: noisy readout of the screening state; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = screen on proxies, action 1 = verify traction numbers,
# action 2 = commit to a meeting or early check.
B={
  ( (0.78, 0.45, 0.25),
    (0.17, 0.42, 0.45),
    (0.05, 0.13, 0.30) ),
  ( (0.14, 0.06, 0.04),
    (0.78, 0.68, 0.42),
    (0.08, 0.26, 0.54) ),
  ( (0.70, 0.04, 0.10),
    (0.22, 0.16, 0.55),
    (0.08, 0.80, 0.35) )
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
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.5, 0.6, 2.4).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (traction-backed meeting or check)
# and away from o0; the epistemic term IG(u) rewards verification whose outcomes sharpen belief
# about whether the company is proxy-only, verifiably traction-backed, or committed.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy selects u1 (verify);
# at high belief in s1 it selects u2 (commit); at high belief in s2 it returns to u1 to
# re-verify traction, switching back to u2 when verification decays toward s1.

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

Traction-First Seed Screen v2 - GNN representation of a16z Big Ideas 2027 idea M34 (Jacqueline Young: "Revenue is the new pre-seed").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
