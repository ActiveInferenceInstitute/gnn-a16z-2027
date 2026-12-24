# GNN Model: Hiring-Manager Honeypot

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hiring-Manager Honeypot

## ModelAnnotation

A compact categorical Active Inference model of the public-hiring-manager thesis in "2027 will be the year of “DMing the hiring manager"". The decision maker is a hiring manager choosing how to show up to attract top talent. Hidden state s tracks the hiring funnel: the role is unseen by top talent behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2). Observations o are noisy readouts of the funnel: AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2). Actions u are publish a conventional JD (u0), become the public honeypot (u1), and run upside-down hiring through DMs, group chats, and threads (u2). The preference vector C favors direct candidate DMs over top-talent attention over AI slop and silence, and D starts with most mass on the unseen state. The model is an illustrative decision architecture, not an empirical forecast for any labor market.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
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

# A: noisy readout of the hiring funnel state; columns are P(o | s) and sum to 1.
A={
  (0.86, 0.13, 0.03),
  (0.10, 0.72, 0.14),
  (0.04, 0.15, 0.83)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = conventional JD, action 1 = public honeypot, action 2 = upside-down DM hiring.
B={
  ( (0.84, 0.44, 0.16),
    (0.11, 0.46, 0.34),
    (0.05, 0.10, 0.50) ),
  ( (0.20, 0.06, 0.04),
    (0.68, 0.66, 0.38),
    (0.12, 0.28, 0.58) ),
  ( (0.25, 0.04, 0.02),
    (0.35, 0.28, 0.16),
    (0.40, 0.68, 0.82) )
}

# C: log preferences that favor direct candidate DMs: o0 < o1 < o2.
C={(-2.3, 0.2, 2.6)}

# D: start unseen by top talent behind a conventional JD.
D={(0.76, 0.17, 0.07)}

# E: habit prior tilted toward the conventional JD and careers page.
E={(0.60, 0.28, 0.12)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes the attention funnel: becoming the public honeypot (u1) wins attention and upside-down hiring over DMs (u2) converts attention into direct candidate conversations.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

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

Hiring-Manager Honeypot v1 - GNN representation of a16z Big Ideas 2027 idea M35 (Katie Shwartz: "2027 will be the year of “DMing the hiring manager"").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
