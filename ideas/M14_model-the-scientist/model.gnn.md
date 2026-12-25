# GNN Model: Scientist-Trace R&D Learner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

This is a compact categorical Active Inference model of the "model the scientist" thesis in "Model the scientist, not just the science: AI learns to do R&D". The decision maker is an R&D platform lead choosing how to invest the next unit of effort, and the hidden state s is the platform's R&D capability stage: s[0] nature-only modeling that remains bottlenecked by physical experiments, s[1] a trace-trained apprentice that has learned expert R&D judgment, and s[2] a closed-loop R&D runner whose experimental and expert-grading feedback feed the model. Observations o are noisy capability readouts: o[0] physical-experiment bottleneck, o[1] trace-trained progress, and o[2] R&D outcome gains such as higher fab yields or shorter drug cycles. Actions u are u[0] model nature only, u[1] collect and train on expert traces, and u[2] run closed-loop R&D; C prefers outcome gains over trace-trained progress over physical bottlenecks, and D starts mostly in nature-only modeling with a substantial trace tail. B embeds a reversal: modeling nature is a trap at s[0] but consolidates s[2] by turning fresh loop outcomes into better physical-world models, trace collection is the probe and pathway from s[0] to s[1], and closed-loop R&D converts s[1] to s[2] but stalls from s[0] and erodes s[2] without new modeling. Because capability stage is never directly observed, the platform must infer it from progress signals and change the investment mix as belief updates. The intended adaptive policy collects traces at the broad low-capability prior, shifts to closed-loop runs once trace-trained capability is evident, and consolidates with nature modeling at the closed-loop state; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains; columns s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=model nature only, u[1]=collect expert traces, u[2]=closed-loop R&D
C[3,type=float]         # Log-preference over o: o[2]=outcome gains best, o[1]=trace progress next, o[0]=physical bottleneck worst
D[3,1,type=float]       # Prior over s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner
E[3,type=float]         # Habit prior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
s[3,1,type=float]       # Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner
o[3,1,type=int]         # Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains
u[1,type=int]           # Chosen action index: u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
π[3,type=float]         # Policy posterior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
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

# A: noisy capability readout P(o | s); rows are o[0]=physical bottleneck, o[1]=trace-trained progress,
# o[2]=outcome gains; columns are s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop; every column sums to 1.
A={
  (0.90, 0.14, 0.04),
  (0.08, 0.74, 0.16),
  (0.02, 0.12, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=model nature only: holds the nature-only trap at s0 (next s0=0.86), lets trace capability
# decay from s1 (next s0=0.28), and consolidates closed-loop s2 (next s2=0.81).
# Slice u[1]=collect/train on expert traces: probes from s0 toward s1 (next s1=0.62, s0=0.28),
# sustains s1 (next s1=0.72), and returns some s2 activity toward s1 (0.42).
# Slice u[2]=closed-loop R&D: stalls from s0 (next s0=0.76), converts s1 strongly toward s2 (next s2=0.78),
# and erodes s2 when repeated without new modeling (next s1=0.48, s2=0.34).
B={
  ( (0.86, 0.28, 0.03),
    (0.12, 0.60, 0.16),
    (0.02, 0.12, 0.81) ),
  ( (0.28, 0.10, 0.06),
    (0.62, 0.72, 0.42),
    (0.10, 0.18, 0.52) ),
  ( (0.76, 0.04, 0.18),
    (0.20, 0.18, 0.48),
    (0.04, 0.78, 0.34) )
}

# C: log-preferences over o; outcome gains rank highest, trace-trained progress middling, physical bottleneck lowest.
C={(-2.0, 0.15, 2.25)}

# D: prior over capability stages; nature-only modeling is the default with a substantial trace-trained tail and a small
# closed-loop share, matching the essay's claim that trace collection has begun but most work still models nature.
D={(0.50, 0.32, 0.18)}

# E: habit prior leans toward modeling nature, the familiar AI-for-science default.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model for the scientist-trace R&D learner:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner to
# o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains.
# B[u, s', s] = P(s' | s, u) for u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.0 q(o0 | u) + 0.15 q(o1 | u) + 2.25 q(o2 | u), with C = (-2.0, 0.15, 2.25).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.40, 0.34, 0.26) and gamma = 16.
# Pragmatic work: trace collection is the entry investment at the low-capability prior D (EU 0.094, neg-EFE
# 0.479, policy mass 0.831 vs 0.168 for u2 and 0.00 for u0); closed-loop R&D converts s1 to s2, and
# nature modeling consolidates s2.
# Epistemic work: trace collection is IG-maximal only at pure s0 (IG 0.376 vs 0.300 for u2 and 0.199 for
# u0) and 6/231 nearby grid points; over most of the simplex u2 (115 grid points, mean IG 0.469) and u0
# (110 points, mean IG 0.455) are higher-IG because their outcome spreads separate more states. Trace
# collection is selected at D for pragmatic entry value, not because it leads on IG there.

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

Scientist-Trace R&D Learner v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M14 (Lisha Li: "Model the scientist, not just the science: AI learns to do R&D").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
