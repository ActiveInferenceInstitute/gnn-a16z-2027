# GNN Model: Scientist-Trace R&D Learner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

A compact categorical Active Inference model of the "model the scientist" thesis in "Model the scientist, not just the science: AI learns to do R&D". The decision maker is an R&D platform lead choosing how to invest the next unit of effort, and the hidden state s is the R&D capability stage of the platform: s[0] nature-only modeling that remains bottlenecked by physical experiments, s[1] a trace-trained apprentice that has learned expert R&D judgment, and s[2] a closed-loop R&D runner whose experiments and expert grading feed the model. Observations o are noisy capability readouts: o[0] a physical-experiment bottleneck, o[1] trace-trained progress, and o[2] R&D outcome gains such as higher fab yields or shorter drug cycles. Actions u are u[0] model nature only, u[1] collect and train on expert traces, and u[2] run closed-loop R&D. C prefers outcome gains (o[2] > o[1] > o[0]), D starts mostly in nature-only modeling with a substantial trace-trained tail, and B is state-contingent: modeling nature is a trap at low capability because it holds s[0], but it is the right consolidating move at high capability because it turns fresh loop outcomes into better physical-world models; trace collection moves s[0] to s[1], and closed-loop R&D moves s[1] to s[2] but stalls from s[0] and decays from s[2] when no new modeling follows. Since the capability stage is never observed directly, the platform must infer it from progress signals and change investment as the belief changes. The intended adaptive policy collects traces while mostly nature-only, closes the loop once trace capability is evident, then alternates nature modeling and loop runs to consolidate s[2] and return to trace collection when capability decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=outcome gains; columns s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
E[3,type=float]         # Habit prior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
s[3,1,type=float]       # Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=outcome gains
u[1,type=int]           # Chosen action index: u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: noisy capability readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.84, 0.12, 0.04),
  (0.11, 0.79, 0.10),
  (0.05, 0.09, 0.86)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=model nature only: holds s[0], lets trace capability decay, but consolidates s[2] with fresh loop data.
# Slice u[1]=collect and train on expert traces: moves s[0] to s[1] and sustains s[1], with weaker support at s[2].
# Slice u[2]=run closed-loop R&D: moves s[1] strongly to s[2], stalls from s[0], and erodes s[2] when repeated without new modeling.
B={
  ( (0.82, 0.35, 0.04),
    (0.15, 0.55, 0.18),
    (0.03, 0.10, 0.78) ),
  ( (0.27, 0.08, 0.05),
    (0.68, 0.72, 0.40),
    (0.05, 0.20, 0.55) ),
  ( (0.60, 0.10, 0.10),
    (0.35, 0.20, 0.45),
    (0.05, 0.70, 0.45) )
}

# C: log-preferences; outcome gains rank o[2] > o[1] trace-trained progress > o[0] physical bottleneck.
C={(-1.6, 0.2, 1.8)}

# D: prior over capability stages; nature-only modeling is the default, with trace collection already under way.
D={(0.50, 0.32, 0.18)}

# E: habit prior leans toward modeling nature, the familiar AI-for-science default.
E={(0.40, 0.33, 0.27)}

## Equations

# Generative model for the scientist-trace R&D learner:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop to
# o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains.
# B[u, s', s] = P(s' | s, u) for u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: trace collection and closed-loop runs are preferred when they are likely to
# produce outcome gains (o[2]) rather than another physical-experiment bottleneck (o[0]).
# Epistemic work: an investment is preferred when its readout most sharply separates nature-only,
# trace-trained, and closed-loop capability, which is why exploration matters before committing.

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

Scientist-Trace R&D Learner v2 - Active Inference refinement of a16z Big Ideas 2027 idea M14 (Lisha Li: "Model the scientist, not just the science: AI learns to do R&D").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
