# GNN Model: Containment-and-Monitor Gate

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Containment-and-Monitor Gate

## ModelAnnotation

This is a compact categorical Active Inference model of the AI-safety-as-security thesis in "AI Safety becomes AI Security": the decision maker is an AI product or engineering lead deciding how to gate an LLM or agent deployment as tool access expands. Hidden states track safety posture: s[0] uncontained and unmonitored, s[1] contained and monitored with residual uncertainty, and s[2] verified safe deployment with containment, model security, and monitoring integrated. Observations are noisy telemetry readouts: o[0] unexpected behavior or an escape signal, o[1] contained operation with residual uncertainty, and o[2] verified safe operation, where an uncontained unmonitored agent often looks benign (o1 0.30 and o2 0.16) because failures can be silent without instrumentation. Actions differ in mechanism: u[0] shipping with broad tool access is dangerous from an uncontained s0 and erodes monitored containment from s1, but realizes the value of a verified safe deployment s2; u[1] containing and monitoring restricts and instruments the agent, rescuing s0 into monitored containment and sustaining s1/s2; u[2] testing and hardening is weak before containment, converts monitored s1 into verified safe s2, and re-testing a verified deployment can disturb assurance. C=(-3.0, 0.5, 2.8) ranks verified safe operation above contained uncertainty above unexpected behavior, D=(0.62, 0.26, 0.12) starts mostly uncontained and unmonitored, E=(0.46, 0.34, 0.20) reflects shipping-velocity bias, and the intended gate contains and monitors while uncontained, tests and hardens once monitored, and ships with broad access only after safety is verified; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI safety practice.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=unexpected behavior/escape signal, o[1]=contained with residual uncertainty, o[2]=verified safe operation; columns s[0]=uncontained/unmonitored, s[1]=contained/monitored, s[2]=verified safe deployment
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=ship broad access, u[1]=contain and monitor, u[2]=test and harden
C[3,type=float]         # Log-preference over o: o[2]=verified safe best, o[1]=contained uncertainty next, o[0]=unexpected behavior worst
D[3,1,type=float]       # Prior over s[0]=uncontained/unmonitored, s[1]=contained/monitored, s[2]=verified safe deployment
E[3,type=float]         # Habit prior over u[0]=ship broad access, u[1]=contain and monitor, u[2]=test and harden
s[3,1,type=float]       # Current hidden-state belief: s[0]=uncontained and unmonitored, s[1]=contained and monitored, s[2]=verified safe deployment
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=uncontained, s'[1]=contained and monitored, s'[2]=verified safe
o[3,1,type=int]         # Observation: o[0]=unexpected behavior or escape signal, o[1]=contained with residual uncertainty, o[2]=verified safe operation
u[1,type=int]           # Chosen action index: u[0]=ship with broad tool access, u[1]=contain and monitor, u[2]=test and harden the gate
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

# A: noisy readout of containment and safety status. Rows are o[0]=unexpected
# behavior/escape signal, o[1]=contained with residual uncertainty, o[2]=verified
# safe operation; columns are s[0]=uncontained/unmonitored, s[1]=contained/monitored,
# s[2]=verified safe deployment; every column sums to 1. Asymmetric confusions: an
# uncontained unmonitored agent can look benign (o1 0.30, o2 0.16) because failures
# can be silent without instrumentation, though overt anomaly/escape o0 remains
# 0.54; monitored s1 surfaces anomalies o0 0.12 and reads mostly o1 0.48 with
# verification o2 0.40; verified s2 reads o2 0.80 with residual uncertainty o1 0.18
# and rare overt escape o0 0.02.
A={
  (0.54, 0.12, 0.02),
  (0.30, 0.48, 0.18),
  (0.16, 0.40, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=ship with broad tool access: dangerous from uncontained s0 (s0 0.88,
#   s1 0.08, s2 0.04); broad access erodes contained monitoring s1 (s0 0.60,
#   s1 0.30, s2 0.10); from verified safe s2 widens scope while preserving safety
#   best (s2 0.80, s1 0.16, s0 0.04).
# Slice u[1]=contain and monitor: rescues uncontained s0 into contained/monitored
#   s1 0.74 (s0 0.10, s2 0.16); sustains contained s1 0.64 with some verification
#   s2 0.30 and residual leak s0 0.06; from verified s2 adds oversight overhead but
#   sustains safety s2 0.66 (s1 0.28, s0 0.06).
# Slice u[2]=test and harden the gate: weak/risky before containment from s0
#   (s0 0.64, s1 0.24, s2 0.12); converts monitored s1 into verified safe s2 0.84
#   (s1 0.14, s0 0.02); re-testing/hardening a verified deployment can disturb
#   assurance (s2 0.50, s1 0.34, s0 0.16).
B={
  ( (0.88, 0.60, 0.04),
    (0.08, 0.30, 0.16),
    (0.04, 0.10, 0.80) ),
  ( (0.10, 0.06, 0.06),
    (0.74, 0.64, 0.28),
    (0.16, 0.30, 0.66) ),
  ( (0.64, 0.02, 0.16),
    (0.24, 0.14, 0.34),
    (0.12, 0.84, 0.50) )
}

# C: log-preferences over observations o0 < o1 < o2 (unexpected behavior < contained uncertainty < verified safe).
C={(-3.0, 0.5, 2.8)}

# D: prior over initial hidden states; starts mostly uncontained and unmonitored
# with smaller shares on contained monitoring and verified safety.
D={(0.62, 0.26, 0.12)}

# E: habit prior over actions; reflects shipping-velocity bias toward broad access
# over containment and gate hardening.
E={(0.46, 0.34, 0.20)}

## Equations

# Generative model for the containment-and-monitor gate:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=uncontained/unmonitored, s[1]=contained/monitored,
# s[2]=verified safe deployment to o[0]=unexpected behavior/escape signal,
# o[1]=contained with residual uncertainty, o[2]=verified safe operation.
# B[u, s', s] = P(s' | s, u) for u[0]=ship with broad access, u[1]=contain and
# monitor, u[2]=test and harden the gate.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -3.0 q(o0 | u) + 0.5 q(o1 | u) + 2.8 q(o2 | u), with C = (-3.0, 0.5, 2.8).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.46, 0.34, 0.20) and gamma = 16.
# Mechanism reading: pragmatic value rewards verified safe operation while allowing
# broad tool access; epistemic value rewards containment telemetry from uncontained
# s0 and safety testing from monitored s1. Shipping broad access is risky on s0/s1
# but realizes value on verified s2; testing is weak before containment and can
# disturb assurance if repeated on s2; containment is the rescue and instrumentation move.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M23.json and the manuscript table; no hand-copied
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

Containment-and-Monitor Gate v5 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M23 (Owen Colby: "AI Safety becomes AI Security").
Redesigned A/B/C/D/E with silent-failure observation confusions and containment/testing/shipping transition mechanisms.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
