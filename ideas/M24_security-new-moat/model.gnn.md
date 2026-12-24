# GNN Model: Trust-Moat Investment Game

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Trust-Moat Investment Game

## ModelAnnotation

A compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat". The decision maker is an enterprise software vendor's CEO or leadership team who can rely on obscurity (u0), invest in security hardening (u1), or compete on features (u2). Hidden state s tracks the vendor's position: exposed and distrusted (s0), investing in security (s1), or trust moat established (s2). Observations o are noisy market and security signals: breach or trust loss (o0), hardening visible but unproven (o1), and trusted protector (o2). The preference vector C favors a trusted protector over visible but unproven hardening over a breach or trust loss, and D starts mostly on the exposed state because most systems were protected by obscurity before capable AI attackers. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of vendor trust and security position; columns are P(o | s) and sum to 1.
A={
  (0.69, 0.16, 0.04),
  (0.26, 0.64, 0.16),
  (0.05, 0.20, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = rely on obscurity, action 1 = invest in security hardening, action 2 = compete on features.
B={
  ( (0.80, 0.55, 0.40),
    (0.15, 0.35, 0.35),
    (0.05, 0.10, 0.25) ),
  ( (0.25, 0.05, 0.03),
    (0.55, 0.40, 0.12),
    (0.20, 0.55, 0.85) ),
  ( (0.55, 0.30, 0.25),
    (0.30, 0.45, 0.35),
    (0.15, 0.25, 0.40) )
}

# C: log preferences that favor a trusted protector: o0 < o1 < o2.
C={(-2.5, 0.0, 2.5)}

# D: start mostly exposed and distrusted, before security investment.
D={(0.55, 0.25, 0.20)}

# E: habit leans toward competing on features and underinvesting in security.
E={(0.40, 0.30, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that obscurity and feature competition erode trust under cheap autonomous attacks, while security investment builds a durable trust moat.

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

Trust-Moat Investment Game v1 - GNN representation of a16z Big Ideas 2027 idea M24 (Joel de la Garza: "Security is the New Moat").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
