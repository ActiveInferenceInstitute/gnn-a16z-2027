# GNN Model: Hospital Physical-AI Task Router

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Hospital Physical-AI Task Router

## ModelAnnotation

This is a compact categorical Active Inference model of the physical-AI thesis in "The physical AI revolution": the decision maker is a hospital operations leader or task router deciding how to handle a hands-on care task across clinical and behind-the-scenes work. Hidden state s indexes the task's automation posture: s[0] a human-only bottleneck where scarce, expensive staff cap care, s[1] partial physical-AI assistance that returns some physician hours, and s[2] scaled physical-AI task coverage that expands care supply. Observations are noisy operational readouts: o[0] a staffing constraint that can persist even under partial or scaled automation, o[1] partial automation value that vendor pilots can overstate, and o[2] expanded care supply that scheduling or billing gains can mimic. Actions differ in mechanism: u[0] keeps a task human-only and preserves staffing inertia, u[1] deploys partial physical AI as a pilot that can stall before scaling, and u[2] scales across tasks, which converts tested assistance but backfires when oversight is thin. C=(-1.8, 0.6, 2.0) ranks expanded supply above partial value above staffing constraints, D=(0.52, 0.31, 0.17) starts mostly at the human-only bottleneck with some pilots, E=(0.52, 0.33, 0.15) reflects status-quo bias, and the intended policy pilots with u[1] while constrained, scales with u[2] once partial value appears, and returns to u[1] to sustain coverage; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply; columns s[0]=human-only bottleneck, s[1]=partial physical-AI assistance, s[2]=scaled physical-AI task coverage
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=keep human-only, u[1]=deploy partial physical AI, u[2]=scale across tasks
C[3,type=float]         # Log-preference over o: o[2]=expanded care supply best, o[1]=partial automation value next, o[0]=staffing constraint worst
D[3,1,type=float]       # Prior over s[0]=human-only bottleneck, s[1]=partial physical-AI assistance, s[2]=scaled coverage
E[3,type=float]         # Habit prior over u[0]=keep human-only, u[1]=deploy partial AI, u[2]=scale across tasks
s[3,1,type=float]       # Current hidden-state belief: s[0]=human-only bottleneck, s[1]=partial AI assistance, s[2]=scaled coverage
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=human-only bottleneck, s[1]=partial AI assistance, s[2]=scaled coverage
o[3,1,type=int]         # Observation: o[0]=staffing constraint, o[1]=partial automation value, o[2]=expanded care supply
u[1,type=int]           # Chosen action index: u[0]=keep human-only, u[1]=deploy partial AI, u[2]=scale across tasks
π[3,type=float]         # Policy posterior over u[0]=keep human-only, u[1]=deploy partial AI, u[2]=scale across tasks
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

# A: noisy operational readout P(o | s). Rows are o[0]=staffing constraint,
# o[1]=partial automation value, o[2]=expanded care supply; columns are
# s[0]=human-only bottleneck, s[1]=partial physical-AI assistance, s[2]=scaled coverage.
# Every column sums to 1. Asymmetric confusions: from s0 vendor pilots and
# scheduling or billing gains emit partial value 0.40 and expanded supply 0.12
# while staffing constraint remains 0.48; from s1 staffing constraint persists at
# 0.26 while partial value is 0.64 and expanded supply 0.10; from s2 expanded
# supply is 0.72 with partial value 0.20 and staffing constraint 0.08.
A={
  (0.48, 0.26, 0.08),
  (0.40, 0.64, 0.20),
  (0.12, 0.10, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=keep human-only (status-quo staffing inertia): s0 stays s0 0.88;
#   removing partial assistance reverts s1 to s0 0.62 (s1 0.28, s2 0.10);
#   scaled coverage decays to s0/s1 0.46/0.40 (s2 0.14).
# Slice u[1]=deploy partial physical AI: s0 moves to s1 0.70 with pilot-purgatory
#   s0 0.16 and s2 0.14; s1 sustains s1 0.66 with scale spillover s2 0.24 and
#   s0 0.10; s2 is sustained with human-in-the-loop partial deployment s2 0.72,
#   s1 0.20, s0 0.08.
# Slice u[2]=scale across tasks: premature scale from s0 backfires (s0 0.54,
#   s1 0.28, s2 0.18); s1 converts strongly to s2 0.76 (s1 0.18, s0 0.06);
#   on s2 oversight strain spills back to s1 0.42 and s0 0.20 (s2 0.38).
B={
  ( (0.88, 0.62, 0.46),
    (0.08, 0.28, 0.40),
    (0.04, 0.10, 0.14) ),
  ( (0.16, 0.10, 0.08),
    (0.70, 0.66, 0.20),
    (0.14, 0.24, 0.72) ),
  ( (0.54, 0.06, 0.20),
    (0.28, 0.18, 0.42),
    (0.18, 0.76, 0.38) )
}

# C: log-preferences over o; expanded care supply ranks highest, partial automation
# value next, staffing constraint lowest.
C={(-1.8, 0.6, 2.0)}

# D: prior over automation posture; the human-only bottleneck dominates as the
# current starting point, with partial pilots and a small scaled share.
D={(0.52, 0.31, 0.17)}

# E: habit prior reflects status-quo bias toward human-only staffing and cautious
# partial pilots, underweighting scale-up across tasks.
E={(0.52, 0.33, 0.15)}

## Equations

# Generative model for the hospital physical-AI task router:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=human-only bottleneck, s[1]=partial physical-AI
# assistance, s[2]=scaled coverage to o[0]=staffing constraint, o[1]=partial
# automation value, o[2]=expanded care supply.
# B[u, s', s] = P(s' | s, u) for u[0]=keep human-only, u[1]=deploy partial
# physical AI, u[2]=scale across tasks.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -1.8 q(o0 | u) + 0.6 q(o1 | u) + 2.0 q(o2 | u), with C = (-1.8, 0.6, 2.0).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.52, 0.33, 0.15) and gamma = 16.
# Mechanism reading: pragmatic value rewards relieving the human-only bottleneck and
# expanding care supply; epistemic value rewards actions whose outcomes separate
# automation postures and reveal whether a pilot created real value. u0 preserves
# staffing inertia, u1 converts s0 into partial assistance but can stall before
# scaling, and u2 converts tested s1 into coverage but risks oversight backfire on s0/s2.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M17.json and the manuscript table; no hand-copied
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

Hospital Physical-AI Task Router v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M17 (Eva Steinman & Daisy Wolf: "The physical AI revolution").
Redesigned A/B/C/D/E with domain-specific observation confusions and transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
