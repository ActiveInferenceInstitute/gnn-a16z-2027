# GNN Model: Spec-Led Verification Workflow

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spec-Led Verification Workflow

## ModelAnnotation

This workflow model formalizes the verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". A software team lead chooses how a component is specified, implemented, and verified in an AI-native workflow whose posture is hidden: unverified AI-generated code (s[0]), a machine-checked implementation (s[1]), or a reviewed reusable specification serving as ground truth (s[2]). Observations are a bug or spec gap (o[0]), a proof check succeeding (o[1]), or a spec adopted and reviewed (o[2]), with C = (-2.6, 0.3, 2.2) ranking a reviewed spec above a passing proof above a bug or gap. The actions are reuse and prove open-source fragments (u[0]), generate an implementation and machine-checkable proof (u[1]), and author and gatekeep a reusable specification (u[2]); u[0] is the essay's reuse-and-prove-fragments lever, retained alongside fresh code-plus-proof generation and human spec review. The prior D = (0.64, 0.22, 0.14) starts mostly in unverified AI slop under code-volume pressure, and the lead must infer posture because bug reports, proof checks, and spec-adoption signals are noisy and can bleed across postures. The designed policy generates implementation-plus-proof when unverified code is believed, reuses and proves fragments to retain a checked implementation, and authors or gatekeeps a reusable spec when that ground truth is credible; all three actions are genuine levers and appear in the seed-0 rollout. The model is hand-authored and illustrative, not a forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=bug or spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed; cols s[0]=unverified AI code, s[1]=machine-checked implementation, s[2]=reviewed reusable spec
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=reuse and prove open-source fragments, u[1]=generate implementation and proof, u[2]=author and gatekeep reusable spec; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed
D[3,1,type=float]       # Prior over hidden states s[0]=unverified AI code, s[1]=machine-checked implementation, s[2]=reviewed reusable spec
E[3,type=float]         # Habit prior over actions u[0]=reuse and prove fragments, u[1]=generate implementation and proof, u[2]=author and gatekeep spec
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed
u[1,type=int]           # Chosen action index u[0]=reuse/prove fragments, u[1]=generate implementation+proof, u[2]=author/gatekeep spec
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

# A: noisy likelihood P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=unverified AI-generated code, s[1]=machine-checked
# implementation, s[2]=reviewed reusable specification.
# Observations: o[0]=bug or spec gap, o[1]=proof check succeeds,
# o[2]=spec adopted and reviewed.
A={
  (0.76, 0.14, 0.06),
  (0.17, 0.62, 0.24),
  (0.07, 0.24, 0.70)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=reuse and prove open-source fragments: mostly stalls on unverified
# code (s0->s0 = 0.58, s0->s1 = 0.32), sustains a machine-checked implementation
# through proven fragments (s1->s1 = 0.62, s1->s2 = 0.22), and loses ground if
# applied to a reviewed-spec posture (s2->s0 = 0.32, s2->s1 = 0.42, s2->s2 = 0.26).
# Action u[1]=generate implementation and machine-checkable proof: turns
# unverified code into a checked implementation (s0->s1 = 0.74), churns an
# already checked implementation somewhat (s1->s0 = 0.24, s1->s1 = 0.56) and
# extracts checked code from a reviewed spec (s2->s1 = 0.48, s2->s2 = 0.22).
# Action u[2]=author and gatekeep reusable spec: mostly stalls on unverified code
# (s0->s0 = 0.62), carries spec-bug regression risk from a checked implementation
# (s1->s0 = 0.36, s1->s2 = 0.38, s1->s1 = 0.26), and partially sustains a
# reviewed reusable specification (s2->s2 = 0.40, s2->s1 = 0.32).
B={
  ( (0.58, 0.16, 0.32),
    (0.32, 0.62, 0.42),
    (0.10, 0.22, 0.26) ),
  ( (0.14, 0.24, 0.30),
    (0.74, 0.56, 0.48),
    (0.12, 0.20, 0.22) ),
  ( (0.62, 0.36, 0.28),
    (0.18, 0.26, 0.32),
    (0.20, 0.38, 0.40) )
}

# C: log preferences favor a reviewed reusable specification: o[0] bug/spec gap
# < o[1] proof check succeeds < o[2] spec adopted and reviewed.
C={(-2.6, 0.3, 2.2)}

# D: start mostly in unverified AI-generated code (0.64), with 0.22 checked and
# 0.14 reviewed specs.
D={(0.64, 0.22, 0.14)}

# E: habit prior leans slightly toward generating implementation-plus-proof.
E={(0.34, 0.36, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=bug or spec gap, o[1]=proof check succeeds, o[2]=spec adopted and
# reviewed, for s[0]=unverified AI code, s[1]=machine-checked implementation,
# s[2]=reviewed reusable specification.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.6, 0.3, 2.2) substituted:
#   EU(u) = -2.6 q(o0|u) + 0.3 q(o1|u) + 2.2 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.34, 0.36, 0.30):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[0]=bug/spec gap and
# q(s)=(0.925, 0.059, 0.016):
#   u0 reuse+prove:  EU=-0.698, IG=0.263, neg-EFE=-0.435, q(pi)=~0.000
#   u1 generate+proof: EU=0.175, IG=0.171, neg-EFE=0.346, q(pi)=1.000
#   u2 author spec:  EU=-0.685, IG=0.292, neg-EFE=-0.393, q(pi)=~0.000
# Across a 21x21 belief-simplex grid, u0 reuse+prove is neg-EFE-optimal on
# 26/231 points, u1 generate+proof on 149/231, and u2 author/gatekeep spec on
# 56/231; u2 is IG-maximal on all 231 grid beliefs (mean IG 0.316 vs 0.272 for
# u0 and 0.231 for u1) because spec review is the decisive probe.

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

Spec-Led Verification Workflow v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M27 (Joachim Neu: "AI-native programming changes how we design and verify software (but leave more room for human programmers)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
