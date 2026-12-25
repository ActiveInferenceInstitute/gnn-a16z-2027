# GNN Model: Continuous-Efficacy Defense Stack

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Continuous-Efficacy Defense Stack

## ModelAnnotation

A compact categorical Active Inference model of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy". The decision maker is a CISO or security engineering lead choosing among buying another tool (u0), deploying a defensive swarm to test the stack continuously (u1), or subtracting and narrowing by retiring products and connections (u2). Hidden state s[0..2] tracks the stack's posture: bloated and unproven (s0), continuously tested (s1), or lean and efficacy-proven (s2), while noisy observations o[0..2] read out unproven coverage or expanding exposure (o0), gaps exposed by testing (o1), or efficacy demonstrated with exposure contained (o2). The log-preference vector C ranks demonstrated efficacy with contained exposure above exposed gaps above unproven coverage, and the prior D starts mostly on the bloated unproven stack left by legacy procurement. Because whether products actually stop attacks is not directly observed until agents probe the stack, the agent must infer posture from continuous efficacy telemetry and decide when to test and when to subtract. The intended adaptive policy deploys defensive swarms when the stack looks bloated or unproven, subtracts and narrows once testing has exposed what fails or over-exposes the enterprise, and returns to continuous testing to keep a lean proven stack validated against agentic offense. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the cyber stack in 2027.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven
o[3,1,type=int]         # Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained
u[1,type=int]           # Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm to test, u[2]=subtract and narrow
π[3,type=float]         # Policy over the three actions (u0, u1, u2)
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

# A: noisy readout of stack efficacy and exposure; rows are observations o0/o1/o2,
# columns are hidden states s0/s1/s2, every column sums to 1.
A={
  (0.74, 0.15, 0.04),
  (0.21, 0.67, 0.18),
  (0.05, 0.18, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = buy another tool, action 1 = deploy defensive swarm to test, action 2 = subtract and narrow.
# u0 (buy another tool) bloats the stack and degrades a lean proven one.
# u1 (defensive swarm) moves a bloated stack into continuous testing and preserves a lean proven stack.
# u2 (subtract and narrow) converts a continuously tested stack into a lean efficacy-proven stack,
#    but cannot substitute for testing when the stack is still bloated.
B={
  ( (0.75, 0.35, 0.55),
    (0.18, 0.50, 0.30),
    (0.07, 0.15, 0.15) ),
  ( (0.12, 0.08, 0.05),
    (0.68, 0.52, 0.17),
    (0.20, 0.40, 0.78) ),
  ( (0.30, 0.05, 0.05),
    (0.55, 0.15, 0.25),
    (0.15, 0.80, 0.70) )
}

# C: log-preferences over observations o0 < o1 < o2 (unproven coverage < exposed gaps < demonstrated efficacy).
C={(-2.5, 0.0, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly on the bloated unproven stack of legacy procurement.
D={(0.60, 0.25, 0.15)}

# E: habit prior over actions; favors buying another tool to demonstrate coverage.
E={(0.42, 0.32, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),
#   with q(s_0) initialized from D.
# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].
# Epistemic value (expected state information gain): IG(u) = I(S'; O)
#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).
# The pragmatic term rewards demonstrated efficacy with contained exposure (o2); the epistemic
# term rewards probing actions that make stack efficacy measurable and resolve exposure uncertainty.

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
gamma: 16.0

## Footer

Continuous-Efficacy Defense Stack v2 - GNN representation of a16z Big Ideas 2027 idea M22 (Stephenie Zhang: "The cyber stack (finally) gets rebuilt for efficacy").
v2 Active Inference refinement: state-contingent transitions, explicit EU/IG decomposition, and belief-contingent policy.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
