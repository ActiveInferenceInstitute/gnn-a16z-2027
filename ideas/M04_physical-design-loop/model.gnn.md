# GNN Model: Physical Design Verification Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Physical Design Verification Loop

## ModelAnnotation

A compact categorical Active Inference model of Shangda Xu's "The next killer model use case is physical design", in which electrical and mechanical engineering gets the fast edit-check-retry loop that LLMs first brought to coding, tempered by a slower and less deterministic physical world. The decision maker is a physical-design engineer or AI design agent choosing the next verification step. Hidden state s tracks design verification: an unverified design (s0), a digitally verified design (s1), or a physically validated prototype (s2). Observations o are noisy readouts of verification: verification failures (o0), digital checks pass (o1), and physical test confirms (o2). Actions u are running the AI edit-and-check CAD loop (u0), running simulation and world models (u1), and building, measuring, and testing physically (u2). The preference vector C favors a confirmed working design (o2 over o1 over o0), and D starts the design mostly unverified. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the design's verification stage; columns sum to 1.
A={
  (0.78, 0.12, 0.04),
  (0.17, 0.70, 0.21),
  (0.05, 0.18, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = AI edit-and-check CAD loop, action 1 = simulation and world model,
# action 2 = build, measure, and test.
B={
  ( (0.40, 0.15, 0.03),
    (0.52, 0.75, 0.12),
    (0.08, 0.10, 0.85) ),
  ( (0.35, 0.12, 0.03),
    (0.50, 0.63, 0.17),
    (0.15, 0.25, 0.80) ),
  ( (0.35, 0.08, 0.02),
    (0.45, 0.42, 0.08),
    (0.20, 0.50, 0.90) )
}

# C: log preferences that favor a confirmed working design: o0 < o1 < o2.
C={(-2.2, 0.7, 2.2)}

# D: start mostly unverified, before the edit-check-test loop has run.
D={(0.55, 0.30, 0.15)}

# E: mild habit prior across the three loop actions.
E={(0.35, 0.35, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B encodes that AI edit-and-check iterations quickly verify digital rules, simulation
# adds robustness before fabrication, and physical build-measure-test confirms a prototype
# slowly and less deterministically.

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

Physical Design Verification Loop v1 - GNN representation of a16z Big Ideas 2027 idea M04 (Shangda Xu, Growth: "The next killer model use case is physical design").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
