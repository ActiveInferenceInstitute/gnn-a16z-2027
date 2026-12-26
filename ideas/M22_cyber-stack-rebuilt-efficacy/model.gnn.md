# GNN Model: Continuous-Efficacy Defense Stack

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Continuous-Efficacy Defense Stack

## ModelAnnotation

This is a compact categorical Active Inference model of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy": the decision maker is a CISO or security engineering lead evolving an enterprise stack against machine-speed agentic offense. Hidden states track stack posture: s[0] a bloated unproven stack of overlapping tools and expanded attack surface, s[1] a continuously tested stack where defensive agents probe and operate it and expose gaps, and s[2] a lean efficacy-proven stack where unnecessary products and connections are removed and remaining protection is justified. Observations are noisy efficacy-and-exposure readouts: o[0] unproven coverage or expanding exposure, o[1] gaps exposed by testing, and o[2] efficacy demonstrated with exposure contained, where procurement coverage dashboards can make a bloated stack masquerade as demonstrated efficacy. Actions differ in mechanism: u[0] buying another tool bloats the stack and expands permissions and connections, u[1] deploying a defensive swarm continuously probes and operates the stack, exposing gaps and sustaining testing, and u[2] subtracting and narrowing retires products and connections, converting a tested stack into a lean proven one but over-subtracting or subtracting blindly from a bloated stack. C=(-2.7, 0.1, 2.9) ranks demonstrated efficacy with contained exposure above exposed gaps above unproven coverage, D=(0.62, 0.25, 0.13) starts mostly on the bloated unproven legacy stack with some testing and proven pockets, E=(0.48, 0.31, 0.21) reflects procurement coverage habit, and the intended policy deploys the swarm while bloated, subtracts once testing has exposed gaps, and returns to the swarm to sustain a lean stack; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the cyber stack in 2027.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=unproven coverage/expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained; columns s[0]=bloated unproven, s[1]=continuously tested, s[2]=lean efficacy-proven
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=buy another tool, u[1]=deploy defensive swarm, u[2]=subtract and narrow
C[3,type=float]         # Log-preference over o: o[2]=efficacy demonstrated best, o[1]=gaps exposed next, o[0]=unproven/exposed worst
D[3,1,type=float]       # Prior over s[0]=bloated unproven, s[1]=continuously tested, s[2]=lean efficacy-proven
E[3,type=float]         # Habit prior over u[0]=buy another tool, u[1]=deploy defensive swarm, u[2]=subtract and narrow
s[3,1,type=float]       # Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven
o[3,1,type=int]         # Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained
u[1,type=int]           # Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm, u[2]=subtract and narrow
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

# A: noisy readout of stack efficacy and exposure. Rows are o[0]=unproven
# coverage/expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy
# demonstrated and exposure contained; columns are s[0]=bloated unproven,
# s[1]=continuously tested, s[2]=lean efficacy-proven; every column sums to 1.
# Asymmetric confusions: procurement coverage claims make bloated s0 emit o2
# efficacy at 0.22 and o1 gaps at 0.16 while unproven exposure is 0.62; tested s1
# exposes gaps at 0.54 but can read as unproven exposure 0.30 or efficacy 0.16;
# lean proven s2 emits efficacy 0.82 with gaps 0.16 and almost no unproven readout 0.02.
A={
  (0.62, 0.30, 0.02),
  (0.16, 0.54, 0.16),
  (0.22, 0.16, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=buy another tool (bloat and attack-surface spillover): s0 stays s0 0.90;
#   tested s1 degrades to s0/s1/s2 0.58/0.30/0.12; lean proven s2 degrades to
#   0.38/0.48/0.14 as new permissions and connections expand reach.
# Slice u[1]=deploy defensive swarm (continuous probing and operating): from bloated
#   s0 exposes gaps and moves to tested s1 0.66 (s0 0.18, s2 0.16); from tested s1
#   sustains s1 0.74 with s2 0.22 and re-exposure s0 0.04; from lean s2 sustains
#   efficacy under continuous validation s2 0.66 (s1 0.28, s0 0.06).
# Slice u[2]=subtract and narrow: blind subtraction from bloated s0 is weak (s0 0.52,
#   s1 0.32, s2 0.16); from tested s1 converts to lean efficacy-proven s2 0.82
#   (s1 0.16, s0 0.02); from lean s2 over-subtraction removes redundancy and
#   re-exposes gaps (s2 0.32, s1 0.44, s0 0.24).
B={
  ( (0.90, 0.58, 0.38),
    (0.06, 0.30, 0.48),
    (0.04, 0.12, 0.14) ),
  ( (0.18, 0.04, 0.06),
    (0.66, 0.74, 0.28),
    (0.16, 0.22, 0.66) ),
  ( (0.52, 0.02, 0.24),
    (0.32, 0.16, 0.44),
    (0.16, 0.82, 0.32) )
}

# C: log-preferences over observations o0 < o1 < o2 (unproven coverage < gaps exposed < demonstrated efficacy).
C={(-2.7, 0.1, 2.9)}

# D: prior over initial hidden states; starts mostly on the bloated unproven
# legacy stack with smaller shares on continuous testing and proven efficacy.
D={(0.62, 0.25, 0.13)}

# E: habit prior over actions; favors buying another tool to demonstrate coverage
# over deploying a swarm or subtracting.
E={(0.48, 0.31, 0.21)}

## Equations

# Generative model for the continuous-efficacy defense stack:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=bloated unproven, s[1]=continuously tested,
# s[2]=lean efficacy-proven to o[0]=unproven coverage/expanding exposure,
# o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained.
# B[u, s', s] = P(s' | s, u) for u[0]=buy another tool, u[1]=deploy defensive swarm,
# u[2]=subtract and narrow.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.7 q(o0 | u) + 0.1 q(o1 | u) + 2.9 q(o2 | u), with C = (-2.7, 0.1, 2.9).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.48, 0.31, 0.21) and gamma = 16.
# Mechanism reading: pragmatic value rewards demonstrated efficacy with contained
# exposure; epistemic value rewards swarm testing from bloated and tested postures
# because telemetry spreads predicted posture across outcomes and exposes gaps.
# Subtraction converts tested s1 to lean proven s2 but is blind from s0 and can
# over-cut s2; buying another tool bloats the stack and concentrates readouts on o0.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M22.json and the manuscript table; no hand-copied
# numerics are asserted here.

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

Continuous-Efficacy Defense Stack v4 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M22 (Stephenie Zhang: "The cyber stack (finally) gets rebuilt for efficacy").
Redesigned A/B/C/D/E with procurement-efficacy false positives and swarm/subtraction transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
