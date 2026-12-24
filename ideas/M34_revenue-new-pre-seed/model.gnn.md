# GNN Model: Traction-First Seed Screen

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Traction-First Seed Screen

## ModelAnnotation

A compact categorical Active Inference model of the traction-first screening thesis in "Revenue is the new pre-seed". The decision maker is a seed investor's screening agent choosing how to evaluate a company at the first screen. Hidden state s tracks the basis of the screening relationship: an unverified proxy match built on name, school, last employer, or warm introduction (s0), verified traction measured from billing, bank, cap table, and product usage (s1), or a traction-backed commitment to a meeting or early check (s2). Observations o are noisy readouts of what the screen sees: proxy signals only (o0), verified traction numbers (o1), and a traction-backed meeting or check (o2). Actions u are screen on proxies (u0), verify traction numbers (u1), and commit to a meeting or early check (u2). The preference vector C favors traction-backed advancement over verified numbers over proxy signals, and D starts with most mass on the unverified proxy state. The model is an illustrative decision architecture, not an empirical forecast for any company or fund.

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

# A: noisy readout of the screening state; columns are P(o | s) and sum to 1.
A={
  (0.85, 0.16, 0.05),
  (0.11, 0.70, 0.12),
  (0.04, 0.14, 0.83)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = screen on proxies, action 1 = verify traction numbers, action 2 = commit to meeting or early check.
B={
  ( (0.78, 0.40, 0.18),
    (0.12, 0.50, 0.37),
    (0.10, 0.10, 0.45) ),
  ( (0.22, 0.05, 0.04),
    (0.68, 0.70, 0.41),
    (0.10, 0.25, 0.55) ),
  ( (0.55, 0.03, 0.02),
    (0.25, 0.27, 0.18),
    (0.20, 0.70, 0.80) )
}

# C: log preferences that favor traction-backed advancement: o0 < o1 < o2.
C={(-2.5, 0.6, 2.4)}

# D: start with most mass on the unverified proxy state.
D={(0.78, 0.16, 0.06)}

# E: habit prior tilted toward proxy and intro screening.
E={(0.62, 0.24, 0.14)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes the screening path: verifying numbers (u1) moves mass into verified traction and committing to a meeting or check (u2) converts verified traction into a traction-backed commitment.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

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

Traction-First Seed Screen v1 - GNN representation of a16z Big Ideas 2027 idea M34 (Jacqueline Young: "Revenue is the new pre-seed").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
