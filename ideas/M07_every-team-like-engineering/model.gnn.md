# GNN Model: Goal-to-Experiment Business Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Goal-to-Experiment Business Loop

## ModelAnnotation

A compact categorical Active Inference model of the goal-to-experiment loop in "Every team operates like engineering", in which the decision maker is an experiment-orchestrating agent (or the business experiment system guiding it) pursuing a measurable business goal such as more qualified leads on the same budget. Hidden state s tracks how far the loop has progressed: off-target and uncalibrated (s0), a promising candidate under live test (s1), or a validated outcome (s2). Observations o are noisy readouts of experiment evidence—a prediction-reality gap (o0), a promising but unconfirmed signal (o1), and validated goal progress (o2)—and actions u are simulate candidates cheaply (u0), run a small live pilot (u1), and scale a validated move while recording the decision (u2). The preference vector C favors validated goal progress (o2 > o1 > o0), and D starts most mass on the uncalibrated state. This is a coarse illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of experiment evidence; columns are P(o | s) and sum to 1.
A={
  (0.78, 0.18, 0.04),
  (0.17, 0.66, 0.16),
  (0.05, 0.16, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = simulate candidates, action 1 = small live pilot, action 2 = scale validated move.
B={
  ( (0.62, 0.20, 0.06),
    (0.33, 0.68, 0.24),
    (0.05, 0.12, 0.70) ),
  ( (0.30, 0.08, 0.02),
    (0.52, 0.42, 0.13),
    (0.18, 0.50, 0.85) ),
  ( (0.55, 0.22, 0.01),
    (0.28, 0.38, 0.09),
    (0.17, 0.40, 0.90) )
}

# C: log preferences that favor validated goal progress: o0 < o1 < o2.
C={(-2.4, -0.3, 2.1)}

# D: start mostly off-target with uncalibrated hypotheses.
D={(0.60, 0.28, 0.12)}

# E: habit prior leans toward cheap simulation.
E={(0.45, 0.33, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes cheap simulated experiments strong for exploration, small live pilots the main route to validation, and premature scaling likely to regress.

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

Goal-to-Experiment Business Loop v1 - GNN representation of a16z Big Ideas 2027 idea M07 (Seema Amble, Apps: "Every team operates like engineering").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
