# GNN Model: Model-Formulation Search Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Model-Formulation Search Loop

## ModelAnnotation

A compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling". The decision maker is an applied mathematician or modeling lead choosing among hand-formulating a model from experience (u0), using AI tools to generate alternative formalizations (u1), or stress-testing a candidate against the real-world problem (u2). Hidden state s[0..2] tracks formulation quality: ill-posed or bloated (s0), a promising candidate (s1), or a balanced model that is both tractable and sharp (s2), while noisy observations o[0..2] read out an intractable or uninformative formulation (o0), partial promise (o1), or a tractable and sharp formulation (o2). The vector C=(-2.5, 0.0, 2.5) ranks tractable sharp models above partial promise above intractable bloated ones, and D=(0.64, 0.23, 0.13) starts mostly on the ill-posed state because formulation begins with trial and error. Because formulation quality is not directly observed, the agent must infer it from noisy tractability and sharpness feedback and weigh AI generation's broad, informative search against stress-testing's pragmatic conversion and hand-formulation's consolidation. AI generation is exercised on every seed 0-4 and on the seed-0 rollout (u0=5, u1=4, u2=1), switching as the belief moves from ill-posed toward promising and balanced models. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI's effect on mathematical modeling productivity.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations o0/o1/o2, columns hidden states s0/s1/s2
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]         # Log-preference vector over observations: o0=intractable, o1=partial promise, o2=tractable and sharp
D[3,1,type=float]       # Prior over initial hidden states: s0=ill-posed/bloated, s1=promising candidate, s2=balanced model
E[3,type=float]         # Habit prior over actions: u0=hand-formulate, u1=AI-generate alternatives, u2=stress-test
s[3,1,type=float]       # Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model
s_prime[3,1,type=float] # Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced
o[3,1,type=int]         # Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp
u[1,type=int]           # Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem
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

# A: noisy tractability/sharpness readout. Rows are observations o0/o1/o2 and columns
# are hidden states s0/s1/s2; every column sums to 1. s0 emits o0 with 0.74, s1 emits
# o1 with 0.62, and s2 emits o2 with 0.74, with asymmetric confusion (s0 can read as
# o1 with 0.20; s2 can read as o0 with 0.10).
A={
  (0.74, 0.20, 0.10),
  (0.18, 0.62, 0.16),
  (0.08, 0.18, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s0/s1/s2 and columns are previous states s0/s1/s2; every
# column sums to 1.
# u0 (hand-formulate from experience) is slow from s0 (stays s0 0.72), can advance
#    s1 toward balanced (s2=0.36), and consolidates a balanced model best (column s2
#    has s2=0.72 with 0.14 leak to s0 and s1).
# u1 (AI-generate alternatives) spreads formalizations across all three quality
#    statuses from every previous state (columns s0=(0.26,0.40,0.34),
#    s1=(0.20,0.40,0.40), s2=(0.24,0.40,0.36)), giving broad evaluation feedback;
#    churning alternatives also disturbs a balanced model.
# u2 (stress-test against the problem) is weak on an ill-posed formulation (column s0
#    stays s0 0.56), converts a promising candidate into a balanced model (column s1
#    has s2=0.72), and confirms a balanced model less strongly than u0 (column s2 has
#    s2=0.56 with 0.26 leak to s1).
B={
  ( (0.72, 0.18, 0.14),
    (0.22, 0.46, 0.14),
    (0.06, 0.36, 0.72) ),
  ( (0.26, 0.20, 0.24),
    (0.40, 0.40, 0.40),
    (0.34, 0.40, 0.36) ),
  ( (0.56, 0.07, 0.18),
    (0.30, 0.21, 0.26),
    (0.14, 0.72, 0.56) )
}

# C: log-preferences over observations o0 < o1 < o2 (intractable < partial promise < tractable and sharp).
C={(-2.5, 0.0, 2.5)}

# D: prior over initial hidden states s0/s1/s2; starts mostly on an ill-posed or
# bloated formulation with smaller shares on promising and balanced models.
D={(0.64, 0.23, 0.13)}

# E: habit prior over actions; mildly leans toward hand-formulation from experience.
E={(0.38, 0.34, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Prediction under action u: q(s') = B[u] q(s), and predicted observation
# q(o | u) = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observing o_t:
#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),
#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.
# Pragmatic value (explicit C substitution):
#   EU(u) = sum_o q(o | u) C[o] = -2.5 q(o0 | u) + 0.0 q(o1 | u) + 2.5 q(o2 | u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and
#   E = (0.38, 0.34, 0.28); action u_t ~ q(pi).
# Worked one-step check at the prior D = (0.64, 0.23, 0.13):
#   u0: EU = -0.528, IG = 0.275, neg-EFE = -0.253, q(pi = u0) = 0.000
#   u1: EU = +0.148, IG = 0.280, neg-EFE = +0.428, q(pi = u1) = 0.989
#   u2: EU = -0.145, IG = 0.302, neg-EFE = +0.157, q(pi = u2) = 0.011
# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u2 (p = 1.000); s2 -> u0 (p = 0.991).
# Epistemic reading: u1 is IG-maximal at every pure state (0.282 at s0, 0.272 at s1,
# 0.279 at s2); across the 21x21 simplex grid mean IG is nearly equal across actions
# (0.278 u0, 0.278 u1, 0.275 u2) and u0 wins the largest number of grid points (101
# versus 61 for u1 and 69 for u2). At the prior D, u2 has slightly higher IG
# (0.302 vs 0.280) but much lower expected utility, so u1 is chosen on both terms near
# s0 and on pragmatics elsewhere.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10
gamma: 16.0

## Footer

Model-Formulation Search Loop v3 - GNN representation of a16z Big Ideas 2027 idea M20 (Tim Roughgarden: "AI-assisted mathematical modeling").
v2/v3 Active Inference refinement: distinct idea-specific observation noise and transitions, explicit EU/IG decomposition, and belief-contingent policy with the AI-generation action exercised.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
