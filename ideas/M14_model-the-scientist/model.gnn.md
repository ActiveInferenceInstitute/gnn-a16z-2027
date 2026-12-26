# GNN Model: Scientist-Trace R&D Learner

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

A categorical Active Inference model of Lisha Li's 'model the scientist, not just the science' thesis, in which the decision maker is an R&D platform or AI-for-science lead choosing how to invest in modeling nature, collecting expert R&D traces, and running closed-loop experimental programs. Hidden state s[0] is nature-only modeling, s[1] is a trace-trained R&D apprentice, and s[2] is a closed-loop R&D runner; observations o[0] are a physical-experiment bottleneck, o[1] is trace-trained progress, and o[2] are R&D outcome gains such as fab yields or shorter drug cycles. Actions u[0] model nature only, u[1] collect and train on expert traces, and u[2] run closed-loop R&D. Observation noise reflects real R&D confounding and physical bottlenecks: outcome gains can arise from unrelated process engineering in s[0] (o[2] 0.28), trace-trained progress is noisy across states (0.18/0.54/0.40), and even a closed-loop runner still hits physical-experiment bottlenecks (o[0] 0.16 in s[2]) with only o[2] 0.44 confirmed outcome gains. The log-preference vector C = (-2.3, 0.25, 2.4) ranks outcome gains above trace-trained progress above bottleneck, the prior D = (0.56, 0.26, 0.18) starts mostly in nature-only modeling, and the habit prior E = (0.48, 0.28, 0.24) still tilts toward the familiar nature-modeling default but gives trace collection and closed-loop exploration meaningful weight rather than acting as a pure status-quo habit; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=physical bottleneck: experiments slow and expensive, model predictions do not speed R&D outcomes, o[1]=trace-trained progress: better expert judgment on R&D sequences and use of experimental feedback, o[2]=R&D outcome gains: higher fab yields or shorter drug cycles, plus new mechanistic data (can be confounded)
D[3,1,type=float]       # Prior over initial hidden states: s[0]=nature-only modeling: predicts proteins, materials, or cells but lacks expert R&D process knowledge, s[1]=trace-trained R&D apprentice: learned from expert traces, can interpret results and propose next steps, s[2]=closed-loop R&D runner: iterative programs with experimental feedback and expert grading feeding back
E[3,type=float]         # Habit prior over actions: u[0]=model nature only: train foundation models on natural-world data (proteins, materials, cells), u[1]=collect and train on expert R&D traces from notebooks, instrument logs, simulations with expert grading, u[2]=run closed-loop R&D, feeding experimental outcomes back into training
s[3,1,type=float]       # Current hidden-state belief over s[0]=nature-only modeling: predicts proteins, materials, or cells but lacks expert R&D process knowledge, s[1]=trace-trained R&D apprentice: learned from expert traces, can interpret results and propose next steps, s[2]=closed-loop R&D runner: iterative programs with experimental feedback and expert grading feeding back
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=physical bottleneck: experiments slow and expensive, model predictions do not speed R&D outcomes, o[1]=trace-trained progress: better expert judgment on R&D sequences and use of experimental feedback, o[2]=R&D outcome gains: higher fab yields or shorter drug cycles, plus new mechanistic data (can be confounded)
u[1,type=int]           # Chosen action index: u[0]=model nature only: train foundation models on natural-world data (proteins, materials, cells), u[1]=collect and train on expert R&D traces from notebooks, instrument logs, simulations with expert grading, u[2]=run closed-loop R&D, feeding experimental outcomes back into training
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

# A: P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains.
# Outcome gains are heavily confounded by unrelated process work in s0 (o[2] 0.28 vs o[1] 0.18),
# trace-trained progress is noisy across all states (0.18/0.54/0.40), and even a closed-loop runner
# hits physical-experiment bottlenecks (o[0] 0.16 in s2) with only o[2] 0.44 confirmed outcome gains.
A={
  (0.54, 0.24, 0.16),
  (0.18, 0.54, 0.40),
  (0.28, 0.22, 0.44)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=nature-only modeling, s[1]=trace-trained apprentice, s[2]=closed-loop R&D runner.
# u[0] model nature only: traps nature-only s0 (s0 0.84, s1 0.10, s2 0.06), erodes trace training
#   from s1 (s0 0.36, s1 0.44, s2 0.20), and consolidates closed-loop s2 by turning outcome data
#   into physical mechanisms (s2 0.66, s1 0.24, s0 0.10).
# u[1] collect/train expert traces: opens s0 toward apprentice s1 (s1 0.64, s0 0.22, s2 0.14),
#   sustains s1 (s1 0.64, s2 0.28, s0 0.08), and harvests traces from s2 while cooling the loop
#   (s2 0.42, s1 0.48, s0 0.10).
# u[2] closed-loop R&D: stalls from s0 when experiments lack process knowledge (s0 0.72, s1 0.20,
#   s2 0.08), converts s1 strongly to s2 (s2 0.78, s1 0.16, s0 0.06), and erodes s2 when repeated
#   without new modeling or hypotheses (s2 0.36, s1 0.50, s0 0.14).
B={
  ( (0.84, 0.36, 0.10),
    (0.10, 0.44, 0.24),
    (0.06, 0.20, 0.66) ),
  ( (0.22, 0.08, 0.10),
    (0.64, 0.64, 0.48),
    (0.14, 0.28, 0.42) ),
  ( (0.72, 0.06, 0.14),
    (0.20, 0.16, 0.50),
    (0.08, 0.78, 0.36) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-2.30, 0.25, 2.40)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.56, 0.26, 0.18)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.48, 0.28, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=physical bottleneck: experiments slow and expensive, model predictions do not speed R&D outcomes, o[1]=trace-trained progress: better expert judgment on R&D sequences and use of experimental feedback,
# o[2]=R&D outcome gains: higher fab yields or shorter drug cycles, plus new mechanistic data (can be confounded); s[0]=nature-only modeling: predicts proteins, materials, or cells but lacks expert R&D process knowledge,
# s[1]=trace-trained R&D apprentice: learned from expert traces, can interpret results and propose next steps, s[2]=closed-loop R&D runner: iterative programs with experimental feedback and expert grading feeding back.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=model nature only: train foundation models on natural-world data (proteins, materials, cells),
# u[1]=collect and train on expert R&D traces from notebooks, instrument logs, simulations with expert grading, u[2]=run closed-loop R&D, feeding experimental outcomes back into training.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.30 q(o0 | u) + 0.25 q(o1 | u) + 2.40 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.48, 0.28, 0.24)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: collecting expert traces u[1] is the entry investment from nature-only s[0];
# closed-loop R&D u[2] converts trace-trained s[1] into s[2]; modeling nature u[0] consolidates
# mechanisms from closed-loop s[2] but traps s[0] and erodes s[1].
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M14.json and the manuscript table.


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

Scientist-Trace R&D Learner v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M14 (Lisha Li, Infra: "Model the scientist, not just the science: AI learns to do R&D").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
