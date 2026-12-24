# GNN Model: Sovereign Enterprise Reward Model

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Sovereign Enterprise Reward Model

## ModelAnnotation

A compact categorical Active Inference model of the enterprise-ownership thesis in "In 2027, enterprises will take back ownership of their intelligence", in which the decision maker is an enterprise AI lead, working with a vertical AI partner, deciding how to build and deploy intelligence on the company's proprietary data. Hidden state s tracks the enterprise's position: generic and moat-exposed (s0), a proprietary reward model in calibration (s1), or sovereign specialized intelligence (s2). Observations o are noisy readouts of program evidence—a data and rubric gap (o0), specialization gains emerging (o1), and defensible performance on the company's own tasks (o2)—and actions u are share data or rent generic AI (u0), build a proprietary reward model from past decisions and expert rubrics (u1), and deploy and refine the specialized model in production (u2). The preference vector C favors defensible specialized performance (o2 > o1 > o0), and D starts heavily on the generic moat-exposed state. This is a coarse illustrative decision architecture, not an empirical forecast for any enterprise.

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

# A: noisy readout of enterprise specialization evidence; columns are P(o | s) and sum to 1.
A={
  (0.76, 0.16, 0.05),
  (0.16, 0.66, 0.13),
  (0.08, 0.18, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = share data or rent generic AI, action 1 = build proprietary reward model, action 2 = deploy and refine in production.
B={
  ( (0.68, 0.34, 0.22),
    (0.24, 0.52, 0.28),
    (0.08, 0.14, 0.50) ),
  ( (0.16, 0.05, 0.04),
    (0.66, 0.45, 0.16),
    (0.18, 0.50, 0.80) ),
  ( (0.36, 0.06, 0.02),
    (0.34, 0.24, 0.08),
    (0.30, 0.70, 0.90) )
}

# C: log preferences that favor defensible specialized performance: o0 < o1 < o2.
C={(-2.5, -0.2, 2.3)}

# D: start heavily on the generic, moat-exposed state.
D={(0.64, 0.23, 0.13)}

# E: habit prior tilts toward renting generic capability.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes renting generic AI erode or preserve the moat-exposed state, building a proprietary reward model the main route into calibration, and production deployment the strongest route to sovereign specialized intelligence.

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

Sovereign Enterprise Reward Model v1 - GNN representation of a16z Big Ideas 2027 idea M08 (Angela Strange & James da Costa, Apps: "In 2027, enterprises will take back ownership of their intelligence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
