# GNN Model: Scientist-Trace R&D Learner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

A compact categorical Active Inference model of the "model the scientist" thesis in "Model the scientist, not just the science: AI learns to do R&D". The decision maker is an R&D platform or AI-for-science lead choosing how to invest in modeling nature versus collecting expert R&D traces and running closed-loop experimental programs. Hidden state s tracks the model's R&D capability stage: s[0] nature-only modeling that remains bottlenecked by physical experiments, s[1] trace-trained R&D apprentice that can interpret results and propose next steps, and s[2] closed-loop R&D runner that learns from experimental outcomes and expert grading. Observations o are noisy readouts of R&D progress: o[0] physical bottleneck, o[1] trace-trained progress, and o[2] R&D outcome gains such as higher fab yields or shorter drug discovery cycles. Actions u are u[0] model nature only, u[1] collect and train on expert traces, and u[2] run closed-loop R&D with experimental feedback. Because the capability stage is not directly observed, the platform must infer it from progress signals and spend effort where it unlocks the most information and value; C prefers o[2] > o[1] > o[0], D starts mostly in nature-only modeling, and B makes trace collection the route from s[0] to s[1] and closed-loop experimentation the route from s[1] to s[2]. The intended adaptive policy is to build expert-trace capability first, shift into closed-loop R&D once traces are available, and return to trace collection periodically to keep the learner calibrated. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains; cols s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=model nature only, u[1]=collect/train traces, u[2]=run closed-loop R&D
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
E[3,type=float]         # Habit prior over u[0]=model nature, u[1]=collect traces, u[2]=run closed-loop R&D
s[3,1,type=float]       # Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains
u[1,type=int]           # Chosen action index: u[0]=model nature only, u[1]=collect/train traces, u[2]=run closed-loop R&D
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: noisy readout of R&D capability stage; columns are P(o | s) and sum to 1.
# Columns: s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop runner. Rows: o[0]=physical bottleneck, o[1]=trace progress, o[2]=outcome gains.
A={
  (0.86, 0.14, 0.04),
  (0.11, 0.72, 0.15),
  (0.03, 0.14, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Action u[0] = model nature only: holds s[0] but lets trace-trained or closed-loop capability decay.
# Action u[1] = collect and train on expert traces: moves s[0] to s[1] and sustains s[2] as fresh expert grading arrives.
# Action u[2] = run closed-loop R&D: moves s[1] strongly to s[2], but premature closed-loop use from s[0] barely advances.
B={
  ( (0.88, 0.35, 0.20),
    (0.09, 0.55, 0.50),
    (0.03, 0.10, 0.30) ),
  ( (0.25, 0.10, 0.05),
    (0.62, 0.55, 0.40),
    (0.13, 0.35, 0.55) ),
  ( (0.55, 0.10, 0.05),
    (0.35, 0.25, 0.50),
    (0.10, 0.65, 0.45) )
}

# C: log preferences that favor R&D outcome gains: o[0] < o[1] < o[2].
C={(-1.8, 0.2, 1.7)}

# D: starts mostly in nature-only modeling, with expert-trace work just beginning.
D={(0.50, 0.32, 0.18)}

# E: habit leans toward modeling nature, the natural default for AI for science.
E={(0.42, 0.33, 0.25)}

## Equations

# Generative model for the R&D learner:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=nature-only, s[1]=trace-trained, s[2]=closed-loop to o[0..2];
# B[u, s', s] = P(s' | s, u) encodes how u[0]=model nature, u[1]=collect traces, u[2]=run closed-loop shift capability.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 convention);
# policy posterior q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# The pragmatic term rewards programs that reach R&D outcomes; the epistemic term rewards trace collection and
# experimental feedback that best distinguish whether the model has become a genuine R&D apprentice.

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

Scientist-Trace R&D Learner v2 - v2 Active Inference refinement of a16z Big Ideas 2027 idea M14 (Lisha Li: "Model the scientist, not just the science: AI learns to do R&D").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
