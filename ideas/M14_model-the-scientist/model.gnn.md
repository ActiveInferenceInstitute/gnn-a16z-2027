# GNN Model: Scientist-Trace R&D Learner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

A compact categorical Active Inference model of the "model the scientist" thesis in "Model the scientist, not just the science: AI learns to do R&D". The decision maker is an R&D platform or AI-for-science lead choosing how to invest in modeling nature versus collecting expert R&D traces and running closed-loop experimental programs. Hidden state s tracks the model's R&D capability stage: nature-only modeling (s0), trace-trained R&D apprentice (s1), or closed-loop R&D runner (s2). Observations o are noisy readouts of R&D progress: physical bottleneck (o0), trace-trained progress (o1), and R&D outcome gains (o2). Actions u are model nature only (u0), collect and train on expert traces (u1), and run closed-loop R&D with experimental feedback (u2). The preference vector C favors R&D outcome gains with o2 preferred to o1 preferred to o0, and D starts mostly in the nature-only state. The model is an illustrative decision architecture, not an empirical forecast of AI R&D performance.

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

# A: noisy readout of R&D capability stage; columns are P(o | s) and sum to 1.
A={
  (0.78, 0.14, 0.05),
  (0.17, 0.72, 0.18),
  (0.05, 0.14, 0.77)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = model nature only, action 1 = collect and train on expert traces, action 2 = run closed-loop R&D.
B={
  ( (0.84, 0.08, 0.03),
    (0.10, 0.80, 0.10),
    (0.06, 0.12, 0.87) ),
  ( (0.34, 0.07, 0.03),
    (0.58, 0.43, 0.12),
    (0.08, 0.50, 0.85) ),
  ( (0.42, 0.05, 0.02),
    (0.46, 0.35, 0.08),
    (0.12, 0.60, 0.90) )
}

# C: log preferences that favor R&D outcome gains: o0 < o1 < o2.
C={(-1.8, 0.2, 1.7)}

# D: starts mostly in nature-only modeling, with trace work just beginning.
D={(0.60, 0.28, 0.12)}

# E: habit leans toward modeling nature, the natural default for AI for science.
E={(0.48, 0.28, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# Here B encodes how investing in expert R&D traces and closed-loop experiments moves
# the model from nature-only modeling toward trace-trained and autonomous R&D capability.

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

Scientist-Trace R&D Learner v1 - GNN representation of a16z Big Ideas 2027 idea M14 (Lisha Li: "Model the scientist, not just the science: AI learns to do R&D").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
