# GNN Model: Design-Partner Discovery Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Design-Partner Discovery Loop

## ModelAnnotation

A compact categorical Active Inference model of the design-partner-first playbook in "Build with them, not for them". The decision maker is a founder of a pre-seed or seed-stage startup choosing how to run the next cycle of the discovery loop. Hidden state s tracks the evidence position of the product: speculative build on founder assumptions (s0), partner-shaped learning with a committed design partner (s1), or validated pull with paid contracts and expansion (s2). Observations o are noisy readouts of the loop: thin or no sign-up (o0), partner engagement with real documents and fast fixes (o1), and paid pull and expansion (o2). Actions u are build from the whiteboard (u0), co-build with a design partner (u1), and test paid pull with many prospects and agreed success metrics (u2). The preference vector C favors validated pull over partner engagement over thin sign-up, and D starts skeptically near the speculative-build state. The model is an illustrative decision architecture, not an empirical forecast for any startup or market.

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

# A: noisy readout of the discovery loop's evidence state; columns are P(o | s) and sum to 1.
A={
  (0.78, 0.16, 0.04),
  (0.17, 0.70, 0.16),
  (0.05, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = build from whiteboard, action 1 = co-build with design partner, action 2 = test paid pull.
B={
  ( (0.82, 0.35, 0.15),
    (0.13, 0.55, 0.30),
    (0.05, 0.10, 0.55) ),
  ( (0.18, 0.05, 0.02),
    (0.72, 0.60, 0.28),
    (0.10, 0.35, 0.70) ),
  ( (0.45, 0.08, 0.03),
    (0.35, 0.32, 0.17),
    (0.20, 0.60, 0.80) )
}

# C: log preferences that favor validated pull: o0 < o1 < o2.
C={(-2.4, 0.3, 2.1)}

# D: start skeptical, near the speculative-build state.
D={(0.65, 0.25, 0.10)}

# E: habit prior tilted toward the old build-first playbook.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes the design-partner loop: co-building (u1) moves mass toward partner-shaped learning, and testing paid pull (u2) converts engagement into validated pull.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=12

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
num_timesteps: 12

## Footer

Design-Partner Discovery Loop v1 - GNN representation of a16z Big Ideas 2027 idea M31 (Marcus Segal: "Build with them, not for them").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
