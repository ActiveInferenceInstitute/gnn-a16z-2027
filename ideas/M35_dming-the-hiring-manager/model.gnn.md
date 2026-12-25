# GNN Model: Hiring-Manager Honeypot

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hiring-Manager Honeypot

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the public-hiring-manager thesis in "2027 will be the year of “DMing the hiring manager"", where a hiring manager chooses how to show up to attract top talent. Hidden state s is the attention funnel: the role is unseen by top talent behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2); observations o are noisy readouts of AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2). Actions u are publishing a conventional JD (u0, an illustrative dominated foil), becoming the public honeypot on socials (u1), and running upside-down hiring through DMs, group chats, and threads (u2). C=(-2.3, 0.2, 2.6) orders o0 < o1 < o2, while D=(0.74, 0.18, 0.08) starts mostly unseen with meaningful uncertainty, reflecting companies writing JDs and updating careers pages while struggling to get top talent's attention. Because the funnel state is not directly observed and conventional applications are mostly AI slop, the hiring manager must infer whether the role is unseen, drawing attention, or in direct conversations: becoming the public honeypot has the highest mean information gain and is selected under early uncertainty, upside-down DM hiring converts inferred attention into direct candidate conversations, and public presence sustains those conversations when repeated DM outreach would erode them. On seed 0 the manager alternates between public honeypot presence (u1, 9 times) and upside-down DM hiring (u2, 7 times) with max share 0.562 as attention and DM signals shift belief; conventional JD publishing (u0) is never EFE-optimal over the belief simplex and remains the old-pipeline foil. This is an illustrative model, not an empirical forecast of hiring outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=unseen by top talent, s[1]=honeypot attention, s[2]=upside-down hiring in progress
# Observations o: o[0]=AI slop and silence, o[1]=top-talent attention, o[2]=direct DM from a top candidate
# Actions u: u[0]=publish a conventional JD (illustrative foil), u[1]=become the public honeypot, u[2]=run upside-down DM hiring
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

# A: noisy readout of the attention funnel. Columns s0/s1/s2 sum to 1; an unseen role
# produces mostly AI slop and silence (0.72) with some attention noise (0.20); honeypot
# attention reads sharply as o1 (0.92, with 0.04 in o0 and 0.04 in o2); upside-down hiring
# reads as a direct DM (0.70) with some attention noise (0.20) and slop (0.10).
A={
  (0.72, 0.04, 0.10),
  (0.20, 0.92, 0.20),
  (0.08, 0.04, 0.70)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# Action 0 = publish a conventional JD: keeps the role unseen (0.82 from s0); from s1 it
# regresses to s0 (0.50) or stays in s1 (0.36); from s2 it regresses to s0 (0.37) or s1
# (0.38) with 0.25 left in s2.
# Action 1 = become the public honeypot: spread, probe-like transitions that move s0 toward
# attention (0.52 to s1), keep mass across attention and conversations from s1 (0.43/0.44)
# and from s2 (0.60 to s1 replenishing attention, 0.31 in s2); its mixed columns make it
# the highest-mean-IG action.
# Action 2 = run upside-down DM hiring: stalls from s0 (0.66 back to s0), converts honeypot
# attention into direct DMs (0.83 to s2), and repeated DM hiring without replenishing public
# presence erodes conversations back toward attention (0.62 to s1).
B={
  ( (0.82, 0.50, 0.37),
    (0.11, 0.36, 0.38),
    (0.07, 0.14, 0.25) ),
  ( (0.32, 0.13, 0.09),
    (0.52, 0.43, 0.60),
    (0.16, 0.44, 0.31) ),
  ( (0.66, 0.01, 0.14),
    (0.32, 0.16, 0.62),
    (0.02, 0.83, 0.24) )
}

# C: log preferences that favor direct candidate DMs: o0 < o1 < o2.
C={(-2.3, 0.2, 2.6)}

# D: start unseen by top talent behind a conventional JD, with meaningful uncertainty.
D={(0.74, 0.18, 0.08)}

# E: habit prior tilted toward the conventional JD and careers page.
E={(0.60, 0.28, 0.12)}

## Equations

# Generative model for Hiring-Manager Honeypot:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=unseen by top talent, s1=honeypot attention, s2=upside-down hiring in progress},
# o in {o0=AI slop and silence, o1=top-talent attention, o2=direct DM from a top candidate},
# u in {u0=publish a conventional JD, u1=become the public honeypot, u2=run upside-down DM hiring}.
# A[o, s] = P(o | s) is the noisy readout of the attention funnel; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.3 q(o0 | u) + 0.2 q(o1 | u) + 2.6 q(o2 | u), with C = (-2.3, 0.2, 2.6).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.60, 0.28, 0.12).
# Worked one-step values at the initial prior D = (0.74, 0.18, 0.08):
#    u0: EU=-0.830, IG=0.278, neg-EFE=-0.552, q(pi)=0.000
#    u1: EU= 0.086, IG=0.430, neg-EFE= 0.516, q(pi)=1.000
#    u2: EU=-0.345, IG=0.406, neg-EFE= 0.061, q(pi)=0.000
# The pragmatic term rewards a direct DM from a top candidate (o2) and penalizes AI slop and
# silence (o0); the epistemic term rewards outcomes that separate unseen, attention, and
# conversation states. Over the 21x21 belief simplex u1 has the highest mean IG (0.415) and is
# IG-optimal in 103/231 grid beliefs (u2 78, u0 50); u0 has the highest IG at pure s2 (0.441)
# because it spreads states, but it is pragmatically dominated. u0 is never EFE-optimal
# anywhere on the simplex (0/231) and is a deliberate old-pipeline foil.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (public
# honeypot); at high belief in s1 it selects u2 (upside-down DM hiring). On seed 0 the rollout
# is [1,1,2,1,2,1,1,2,1,2,2,1,2,1,2,1] (counts [0,9,7], max share 0.562), switching as noisy
# attention/DM observations revise belief rather than by fixed cycling.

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

## Footer

Hiring-Manager Honeypot v3 - GNN representation of a16z Big Ideas 2027 idea M35 (Katie Shwartz: "2027 will be the year of “DMing the hiring manager"").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
