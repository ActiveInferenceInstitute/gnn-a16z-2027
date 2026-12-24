# GNN Model: Coordination-Aware Change Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A compact categorical Active Inference model of the coordination capability thesis in "Human coordination becomes a model capability", in which the decision maker is an enterprise change agent, a model pursuing a long-horizon reorganization or diffusion objective, choosing how to handle an organizational coordination bottleneck. Hidden state s tracks coordination progress: coordination blocked (s0), human coordination in progress (s1), or coordination unlocked and diffusing (s2). Observations o are noisy readouts of organizational response—stalled and misaligned (o0), responsive engagement (o1), and aligned adoption (o2)—and actions u are push autonomously through tools (u0), call the right human who can change incentives or authority (u1), and parallelize stakeholder outreach (u2). The preference vector C favors aligned adoption (o2 > o1 > o0), and D starts most mass on the blocked state. This is a coarse illustrative decision architecture, not an empirical forecast of enterprise diffusion.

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

# A: noisy readout of organizational coordination state; columns are P(o | s) and sum to 1.
A={
  (0.74, 0.17, 0.04),
  (0.18, 0.67, 0.14),
  (0.08, 0.16, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = push autonomously, action 1 = call the right human, action 2 = parallelize stakeholder outreach.
B={
  ( (0.76, 0.46, 0.08),
    (0.14, 0.30, 0.14),
    (0.10, 0.24, 0.78) ),
  ( (0.20, 0.06, 0.03),
    (0.58, 0.36, 0.12),
    (0.22, 0.58, 0.85) ),
  ( (0.28, 0.05, 0.02),
    (0.48, 0.25, 0.08),
    (0.24, 0.70, 0.90) )
}

# C: log preferences that favor aligned adoption: o0 < o1 < o2.
C={(-2.3, 0.0, 2.2)}

# D: start heavily on the coordination-blocked state.
D={(0.66, 0.22, 0.12)}

# E: habit prior leans toward pushing autonomously with tools.
E={(0.44, 0.34, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes autonomous tool use stall against coordination blocks, calling the right human the strongest route out of blockage, and parallel outreach the strongest route from engagement to diffusion.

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

Coordination-Aware Change Agent v1 - GNN representation of a16z Big Ideas 2027 idea M09 (Anish Acharya, Apps: "Human coordination becomes a model capability").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
