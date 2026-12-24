# GNN Model: AI-Native Student Venture Launch

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

AI-Native Student Venture Launch

## ModelAnnotation

A compact categorical Active Inference model of the student-entrepreneurship thesis in "The billion $ lemonade stand". The decision maker is a young AI-native founder (a student) deciding what kind of venture to pursue and when to scale it with a fleet of agents. Hidden state s tracks the venture's stage in three states: a passion experiment (s0), a niche product launched (s1), and a global breakout business (s2). Observations o are noisy readouts of traction: lemonade-stand traction (o0), niche traction (o1), and breakout traction (o2). Actions u are build a small lemonade stand (u0), launch a niche passion product (u1), and scale the niche product globally (u2). The preference vector C favors breakout traction over niche traction and niche traction over a tiny local stand, while D starts mostly in the passion-experiment state. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation
u[1,type=int]           # Chosen action index
π[3,type=float]         # Policy over the three actions
G[π,type=float]         # Expected free energy per policy
t[1,type=int]           # Discrete time step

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

# A: noisy readout of venture traction; columns are P(o | s) and sum to 1.
# Observations: o0 = lemonade-stand traction, o1 = niche traction,
# o2 = breakout traction. Hidden states: s0 = passion experiment,
# s1 = niche product launched, s2 = global breakout business.
A={
  (0.70, 0.20, 0.06),
  (0.20, 0.64, 0.18),
  (0.10, 0.16, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = build a small lemonade stand, action 1 = launch a niche passion product,
# action 2 = scale the niche product globally.
B={
  ( (0.76, 0.20, 0.10),
    (0.20, 0.72, 0.22),
    (0.04, 0.08, 0.68) ),
  ( (0.24, 0.06, 0.03),
    (0.68, 0.80, 0.14),
    (0.08, 0.14, 0.83) ),
  ( (0.45, 0.05, 0.02),
    (0.38, 0.30, 0.08),
    (0.17, 0.65, 0.90) )
}

# C: log preferences that favor breakout traction: o0 < o1 < o2.
C={(-2.0, 0.5, 3.0)}

# D: start mostly in the passion-experiment state with agents ready to launch.
D={(0.68, 0.22, 0.10)}

# E: habit prior leans slightly toward a safe small lemonade stand.
E={(0.42, 0.36, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how a small stand, a niche launch, and global scaling move
# a student venture from passion experiment to niche product to breakout business.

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

AI-Native Student Venture Launch v1 - GNN representation of a16z Big Ideas 2027 idea M29 (Jonathan Lai: "The billion $ lemonade stand").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
