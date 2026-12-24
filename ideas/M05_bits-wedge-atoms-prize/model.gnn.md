# GNN Model: Bits-to-Atoms Crossing

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bits-to-Atoms Crossing

## ModelAnnotation

A compact categorical Active Inference model of Troy Kirwin's "Bits are the wedge, atoms are the prize" thesis, in which software-native vertical startups cross into the physical world as robotic foundation models, catalog hardware, and teleoperation lower the hardware barrier. The decision maker is a software-native founder in a niche vertical choosing the next crossing step. Hidden state s tracks the crossing stage: a bits-only wedge (s0), an assisted atoms deployment using glasses or teleoperation (s1), or owned autonomous operations (s2). Observations o are noisy readouts of progress: bits-only traction (o0), partial-autonomy atoms (o1), and autonomous physical work (o2). Actions u are deepening the bits operating system (u0), deploying glasses and teleoperation (u1), and deploying an autonomous machine fleet (u2). The preference vector C favors physical work done by autonomous machines (o2 over o1 over o0), and D starts the team mostly in the bits-only wedge. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the startup's bits-to-atoms crossing stage; columns sum to 1.
A={
  (0.76, 0.15, 0.05),
  (0.19, 0.70, 0.20),
  (0.05, 0.15, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = deepen the bits operating system, action 1 = deploy glasses and
# teleoperation, action 2 = deploy autonomous machine fleet.
B={
  ( (0.80, 0.20, 0.04),
    (0.15, 0.70, 0.16),
    (0.05, 0.10, 0.80) ),
  ( (0.35, 0.10, 0.03),
    (0.55, 0.65, 0.17),
    (0.10, 0.25, 0.80) ),
  ( (0.50, 0.10, 0.01),
    (0.38, 0.35, 0.04),
    (0.12, 0.55, 0.95) )
}

# C: log preferences that favor owned autonomous physical operations: o0 < o1 < o2.
C={(-1.8, 0.3, 2.4)}

# D: start in the bits-only wedge with vertical software ownership and trust.
D={(0.65, 0.25, 0.10)}

# E: habit prior tilted toward shipping software, the founding team's native wedge.
E={(0.50, 0.30, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B encodes that the bits wedge is sticky, glasses and teleoperation produce a
# partial-autonomy data foothold, and autonomous fleets cross most reliably from that
# assisted deployment rather than directly from a bits-only team.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=18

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
num_timesteps: 18

## Footer

Bits-to-Atoms Crossing v1 - GNN representation of a16z Big Ideas 2027 idea M05 (Troy Kirwin, Speedrun: "Bits are the wedge, atoms are the prize").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
