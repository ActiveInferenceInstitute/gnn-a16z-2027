# GNN Model: Continuous-Efficacy Defense Stack

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Continuous-Efficacy Defense Stack

## ModelAnnotation

A compact categorical Active Inference model of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy". The decision maker is a CISO or security engineering lead who can buy another tool (u0), deploy a defensive swarm to test the stack continuously (u1), or subtract and narrow by retiring products and connections (u2). Hidden state s tracks the stack's posture: bloated and unproven (s0), continuously tested (s1), or lean and efficacy-proven (s2). Observations o are noisy readouts of efficacy and exposure: unproven coverage or expanding exposure (o0), gaps exposed by testing (o1), and efficacy demonstrated with exposure contained (o2). The preference vector C favors demonstrated efficacy with contained exposure over exposed gaps over unproven coverage, and D starts mostly on the bloated unproven stack described in the essay. The model is an illustrative decision architecture, not an empirical forecast.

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

# A: noisy readout of stack efficacy and exposure; columns are P(o | s) and sum to 1.
A={
  (0.72, 0.13, 0.04),
  (0.23, 0.67, 0.16),
  (0.05, 0.20, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = buy another tool, action 1 = deploy defensive swarm to test, action 2 = subtract and narrow.
B={
  ( (0.70, 0.35, 0.25),
    (0.20, 0.45, 0.35),
    (0.10, 0.20, 0.40) ),
  ( (0.15, 0.05, 0.05),
    (0.65, 0.45, 0.20),
    (0.20, 0.50, 0.75) ),
  ( (0.20, 0.05, 0.02),
    (0.35, 0.20, 0.08),
    (0.45, 0.75, 0.90) )
}

# C: log preferences that favor demonstrated efficacy with contained exposure: o0 < o1 < o2.
C={(-2.5, 0.0, 2.5)}

# D: start mostly on the bloated unproven stack of legacy procurement.
D={(0.60, 0.25, 0.15)}

# E: habit favors buying another tool to demonstrate coverage.
E={(0.45, 0.30, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)); action selection: u_t ~ q(pi).
# In this idea, B encodes that buying another tool bloats the stack, defensive swarms move it into continuous testing, and subtraction moves a tested stack toward lean proven efficacy.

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

Continuous-Efficacy Defense Stack v1 - GNN representation of a16z Big Ideas 2027 idea M22 (Stephenie Zhang: "The cyber stack (finally) gets rebuilt for efficacy").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
