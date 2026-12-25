# GNN Model: Hiring-Manager Honeypot

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hiring-Manager Honeypot

## ModelAnnotation

A compact illustrative categorical Active Inference model of the public-hiring-manager thesis in "2027 will be the year of “DMing the hiring manager"", where the decision maker is a hiring manager choosing how to show up to attract top talent. Hidden state s tracks the hiring funnel: the role is unseen by top talent behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2). Observations o are noisy readouts of the funnel: AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2). Actions u are publish a conventional JD (u0), become the public honeypot (u1), and run upside-down hiring through DMs, group chats, and threads (u2). C=(-2.3, 0.2, 2.6) orders o0 < o1 < o2, and D=(0.74, 0.18, 0.08) starts with most mass on the unseen state with meaningful uncertainty, reflecting companies writing JDs and updating careers pages while struggling to get top talent's attention. Because the funnel state is not directly observed and conventional applications are mostly AI slop, the hiring manager must infer whether the role is unseen, drawing attention, or in direct conversations and act accordingly: become the public honeypot to win attention, run upside-down DM hiring to convert attention, and maintain public presence to sustain the funnel. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecast of hiring outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=unseen by top talent, s[1]=honeypot attention, s[2]=upside-down hiring in progress
# Observations o: o[0]=AI slop and silence, o[1]=top-talent attention, o[2]=direct DM from a top candidate
# Actions u: u[0]=publish a conventional JD, u[1]=become the public honeypot, u[2]=run upside-down hiring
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

# A: noisy readout of the hiring funnel state; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = publish a conventional JD, action 1 = become the public honeypot,
# action 2 = run upside-down DM hiring.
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
# u in {u0=publish a conventional JD, u1=become the public honeypot, u2=run upside-down hiring}.
# A[o, s] = P(o | s) is the noisy readout of the attention funnel; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.3, 0.2, 2.6).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (direct DM from a top candidate)
# and away from o0; the epistemic term IG(u) rewards actions whose outcomes reveal whether
# top talent is paying attention and starting direct conversations.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy selects u1 (public
# honeypot); at high belief in s1 it selects u2 (upside-down DM hiring); at high belief in s2
# it returns to u1 to replenish attention, switching back to u2 when attention fades.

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

Hiring-Manager Honeypot v2 - GNN representation of a16z Big Ideas 2027 idea M35 (Katie Shwartz: "2027 will be the year of “DMing the hiring manager"").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
