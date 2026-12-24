# GNN Model: Model-Formulation Search Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Model-Formulation Search Loop

## ModelAnnotation

A compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling". The decision maker is an applied mathematician or modeling lead who can hand-formulate a model from experience (u0), use AI tools to generate alternative formalizations (u1), or stress-test a candidate against the real-world problem (u2). Hidden state s tracks the quality of the current formulation: ill-posed or bloated (s0), a promising candidate (s1), or a balanced model that is both tractable and sharp (s2). Observations o are noisy readouts of evaluation feedback: intractable or uninformative (o0), partial promise (o1), and tractable and sharp (o2). The preference vector C favors tractable, sharp formulations over partial promise over intractable ones, and D starts mostly on the ill-posed state because formulation begins with trial and error. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of formulation quality; columns are P(o | s) and sum to 1.
A={
  (0.68, 0.17, 0.05),
  (0.27, 0.68, 0.17),
  (0.05, 0.15, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = hand-formulate, action 1 = AI-generate alternatives, action 2 = stress-test.
B={
  ( (0.60, 0.15, 0.05),
    (0.30, 0.65, 0.15),
    (0.10, 0.20, 0.80) ),
  ( (0.20, 0.05, 0.05),
    (0.60, 0.45, 0.20),
    (0.20, 0.50, 0.75) ),
  ( (0.25, 0.05, 0.02),
    (0.45, 0.25, 0.08),
    (0.30, 0.70, 0.90) )
}

# C: log preferences that favor tractable and sharp models: o0 < o1 < o2.
C={(-2.5, 0.0, 2.5)}

# D: start mostly ill-posed or bloated, as trial and error begins.
D={(0.55, 0.30, 0.15)}

# E: habit leans toward human hand-formulation.
E={(0.40, 0.35, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that AI-generated alternatives rapidly move a formulation from ill-posed to promising, while stress-testing turns promising candidates into balanced models.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10

## Footer

Model-Formulation Search Loop v1 - GNN representation of a16z Big Ideas 2027 idea M20 (Tim Roughgarden: "AI-assisted mathematical modeling").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
