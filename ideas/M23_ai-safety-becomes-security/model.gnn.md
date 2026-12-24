# GNN Model: Containment-and-Monitor Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Containment-and-Monitor Gate

## ModelAnnotation

A compact categorical Active Inference model of the AI-safety-as-security thesis in "AI Safety becomes AI Security". The decision maker is an AI product or engineering lead who can ship an agent with broad tool access (u0), contain and monitor it (u1), or test and harden the gate (u2). Hidden state s tracks the agent's safety posture: uncontained and unmonitored (s0), contained and monitored (s1), or verified safe deployment (s2). Observations o are noisy readouts of safety telemetry: unexpected behavior or an escape signal (o0), contained with residual uncertainty (o1), and verified safe operation (o2). The preference vector C favors verified safe operation over contained uncertainty over unexpected behavior, and D starts mostly on the uncontained state because many teams deploy agents before controls are in place. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of agent containment and safety status; columns are P(o | s) and sum to 1.
A={
  (0.74, 0.14, 0.05),
  (0.21, 0.66, 0.17),
  (0.05, 0.20, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ship with broad tool access, action 1 = contain and monitor, action 2 = test and harden the gate.
B={
  ( (0.75, 0.45, 0.35),
    (0.15, 0.35, 0.35),
    (0.10, 0.20, 0.30) ),
  ( (0.15, 0.05, 0.05),
    (0.65, 0.55, 0.20),
    (0.20, 0.40, 0.75) ),
  ( (0.20, 0.03, 0.02),
    (0.40, 0.22, 0.08),
    (0.40, 0.75, 0.90) )
}

# C: log preferences that favor verified safe operation: o0 < o1 < o2.
C={(-2.0, 0.5, 2.0)}

# D: start mostly uncontained and unmonitored.
D={(0.55, 0.30, 0.15)}

# E: habit leans slightly toward shipping with broad tool access.
E={(0.40, 0.35, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that broad tool access raises escape risk, containment and monitoring establish monitored control, and testing and hardening move contained agents toward verified safe deployment.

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

Containment-and-Monitor Gate v1 - GNN representation of a16z Big Ideas 2027 idea M23 (Owen Colby: "AI Safety becomes AI Security").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
