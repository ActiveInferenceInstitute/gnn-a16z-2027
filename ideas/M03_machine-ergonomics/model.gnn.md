# GNN Model: Machine-Ergonomic Factory Retrofitter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Machine-Ergonomic Factory Retrofitter

## ModelAnnotation

A compact categorical Active Inference model of Will Bitsky's "Machine ergonomics" thesis, in which physical manufacturing infrastructure is retrofitted for intelligent machines after the digital world was retrofitted for agents. The decision maker is a factory operations lead choosing which retrofit lever to apply next. Hidden state s tracks the plant's machine-ergonomic readiness: a human-ergonomic legacy plant (s0), an instrumented human-machine teaming plant (s1), or a machine-ergonomic cellular plant (s2). Observations o are noisy readouts of readiness: human-centric friction (o0), partial instrumentation and teaming (o1), and machine-ergonomic readiness (o2). Actions u are instrumenting for data collection (u0), redesigning for human-machine teaming (u1), and encoding production logic into the factory (u2). The preference vector C favors machine-ergonomic readiness (o2 over o1 over o0), and D starts the plant mostly in the human-ergonomic legacy state. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of the plant's machine-ergonomic readiness; columns sum to 1.
A={
  (0.72, 0.18, 0.06),
  (0.22, 0.62, 0.22),
  (0.06, 0.20, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = instrument for data collection, action 1 = redesign for human-machine
# teaming, action 2 = encode production logic.
B={
  ( (0.50, 0.15, 0.08),
    (0.42, 0.70, 0.27),
    (0.08, 0.15, 0.65) ),
  ( (0.45, 0.10, 0.05),
    (0.45, 0.60, 0.25),
    (0.10, 0.30, 0.70) ),
  ( (0.40, 0.05, 0.03),
    (0.42, 0.40, 0.17),
    (0.18, 0.55, 0.80) )
}

# C: log preferences that favor machine-ergonomic readiness: o0 < o1 < o2.
C={(-2.0, 0.5, 2.5)}

# D: start mostly in the human-ergonomic legacy plant.
D={(0.65, 0.25, 0.10)}

# E: habit prior slightly tilted toward human-machine teaming as the familiar retrofit.
E={(0.30, 0.45, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B encodes that sensor instrumentation first makes plant data machine-readable,
# teaming redesign builds cellular human-machine cells, and encoding production logic
# embodies process knowledge into the factory for training and fleet management.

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

Machine-Ergonomic Factory Retrofitter v1 - GNN representation of a16z Big Ideas 2027 idea M03 (Will Bitsky, American Dynamism: "Machine ergonomics").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
