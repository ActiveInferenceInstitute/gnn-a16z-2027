# GNN Model: Hiring-Manager Honeypot

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hiring-Manager Honeypot

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the public-hiring-manager thesis in “2027 will be the year of ‘DMing the hiring manager’”, where a hiring manager chooses how to show up to attract top talent. Hidden state s is the attention funnel: the role is unseen behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2). Observations o are noisy readouts of AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2); public posts draw slop alongside attention (A[o0|s1]=0.28) and unseen postings can show vanity attention (A[o1|s0]=0.11). Actions u are publishing a conventional JD (u0), becoming the public honeypot on socials (u1), and running upside-down hiring through DMs, group chats, and threads (u2); C=(-2.0, 0.9, 2.7) ranks o0 < o1 < o2 with attention itself positively valued, D=(0.77, 0.17, 0.06) starts mostly unseen, and E=(0.64, 0.26, 0.10) reflects the conventional JD habit. Public honeypot reach converts to direct DMs, repeated DM hiring without replenishing attention erodes conversations back to attention, and conventional JD publishing keeps or regresses the funnel toward slop and silence; this is illustrative, not an empirical forecast of hiring outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=unseen by top talent, s[1]=honeypot attention, s[2]=upside-down hiring in progress
# Observations o: o[0]=AI slop and silence, o[1]=top-talent attention, o[2]=direct DM from a top candidate
# Actions u: u[0]=publish a conventional JD, u[1]=become the public honeypot, u[2]=run upside-down DM hiring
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

# A: noisy readout of the attention funnel. Columns s0/s1/s2 sum to 1. An unseen role
# (s0) produces mostly AI slop and silence (0.84) with little vanity attention (0.11) and
# rare DM noise (0.05). Honeypot attention (s1) reads as top-talent attention (0.65), but
# public posts also draw AI slop (0.28) and some direct DMs (0.07). Upside-down hiring in
# progress (s2) reads as a direct DM (0.66) with continued attention (0.26) and slop noise (0.08).
A={
  (0.84, 0.28, 0.08),
  (0.11, 0.65, 0.26),
  (0.05, 0.07, 0.66)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# u0 publish a conventional JD: keeps the role unseen from s0 (0.82); from s1 process-heavy
# posting submerges the honeypot (0.44 to s0, 0.40 s1, 0.16 s2); from s2 it pulls back toward
# process and attention (0.30 s0, 0.49 s1, 0.21 s2).
# u1 become the public honeypot: turns an unseen role into attention (0.60 to s1 from s0,
# 0.14 to s2), sustains attention from s1 (0.60 s1, 0.28 s2, 0.12 s0), and replenishes
# public presence from conversations (0.46 s2, 0.44 s1, 0.10 s0 from s2).
# u2 run upside-down DM hiring: cold outreach fails from s0 (0.64 stays s0, 0.27 s1, 0.09 s2),
# converts honeypot attention into direct DMs from s1 (0.76 to s2, 0.20 s1, 0.04 s0), and repeated
# DM hiring without fresh public presence erodes conversations back to attention (0.58 s1,
# 0.28 s2, 0.14 s0 from s2).
B={
  ( (0.82, 0.44, 0.30),
    (0.13, 0.40, 0.49),
    (0.05, 0.16, 0.21) ),
  ( (0.26, 0.12, 0.10),
    (0.60, 0.60, 0.44),
    (0.14, 0.28, 0.46) ),
  ( (0.64, 0.04, 0.14),
    (0.27, 0.20, 0.58),
    (0.09, 0.76, 0.28) )
}

# C: log preferences; slop/silence penalized, top-talent attention valued positively, direct candidate DM best.
C={(-2.00, 0.90, 2.70)}

# D: starts mostly unseen by top talent with meaningful uncertainty behind a conventional JD.
D={(0.77, 0.17, 0.06)}

# E: habit prior tilts toward the conventional JD and careers page.
E={(0.64, 0.26, 0.10)}

## Equations

# Generative model for Hiring-Manager Honeypot:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.00 q(o0 | u) +0.90 q(o1 | u) +2.70 q(o2 | u), with C = (-2.00, 0.90, 2.70).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.64, 0.26, 0.10).
#
# Publishing a conventional JD (u0) is the legacy process habit: it keeps the role unseen from
# s0 (0.82), submerges honeypot attention from s1 (0.44 to s0), and pulls conversations back
# toward process/attention from s2 (0.30 s0, 0.49 s1). Becoming the public honeypot (u1) turns
# an unseen role into attention (0.60 to s1 from s0), sustains attention (0.60 s1 from s1),
# and replenishes public presence from conversations (0.46 s2, 0.44 s1 from s2). Upside-down
# DM hiring (u2) converts honeypot attention into direct DMs (0.76 to s2 from s1, 0.20 s1,
# 0.04 s0), fails cold
# from s0 (0.64 s0), and erodes conversations back to attention when repeated without fresh
# reach (0.58 s1 from s2). Public posts draw slop alongside attention (A[o0|s1]=0.28) and
# unseen postings show vanity attention (A[o1|s0]=0.11).
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices
# in evidence/worked_examples/M35.json and the manuscript worked-example table; they
# are not hand-copied here.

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

Hiring-Manager Honeypot v4 - GNN representation of a16z Big Ideas 2027 idea M35 (Katie Shwartz: "2027 will be the year of “DMing the hiring manager"").
Illustrative 3x3x3 categorical POMDP redesigned in v4 with situation-specific asymmetric likelihood, distinct action mechanisms, explicit C substitution, and state-contingent policy; not an empirical forecast.

## Signature

pending
