# GNN Model: Spec-Led Verification Workflow

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spec-Led Verification Workflow

## ModelAnnotation

This workflow model formalizes the AI-native verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". A software team lead chooses how a component is specified, implemented, reused, and verified while its hidden posture is unverified AI-generated code (s[0]), a machine-checked implementation (s[1]), or a reviewed reusable specification serving as ground truth (s[2]). Observations are a bug or spec gap (o[0]), a proof check succeeding (o[1]), and a spec adopted and reviewed (o[2]); shallow proof harnesses can pass on unverified code (0.16), checked implementations still expose spec gaps (0.20), and reviewed specs discharge many downstream proofs (0.36). With C = (-2.9, 0.4, 2.5), generation-plus-proof is the fast exit from unverified code (s0->s1 = 0.68) but churns checked code (s1->s0 = 0.34), reuse-and-prove fragments consolidates checked implementations (s1->s1 = 0.58, s1->s2 = 0.30) while over-reuse erodes a reviewed spec (s2->s0 = 0.18), and spec authoring sustains reviewed specs (s2->s2 = 0.64) while risking spec drift from unverified code (s0->s0 = 0.58). The prior D = (0.62, 0.23, 0.15) starts mostly in unverified code and E = (0.24, 0.52, 0.24) reflects an AI-generation reflex; the model is illustrative, not a forecast.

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

# A: asymmetric P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=unverified AI-generated code, s[1]=machine-checked
# implementation, s[2]=reviewed reusable specification.
# Observations: o[0]=bug or spec gap, o[1]=proof check succeeds,
# o[2]=spec adopted and reviewed.
# Confusions: unverified AI code can pass a shallow or auto-generated proof
# check (o[1]|s0 = 0.16) and carry plausible docs (o[2]|s0 = 0.04); a checked
# implementation still exposes spec or integration gaps (o[0]|s1 = 0.20); a
# reviewed reusable spec discharges many downstream proofs (o[1]|s2 = 0.36)
# while human review can still uncover gaps (o[0]|s2 = 0.14).
A={
  (0.8, 0.2, 0.14),
  (0.16, 0.72, 0.36),
  (0.04, 0.08, 0.5)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=reuse and prove open-source fragments: partially converts
# unverified code through reuse (s0->s1 = 0.40, s0->s0 = 0.48), consolidates a
# checked implementation and extracts reusable interfaces
# (s1->s1 = 0.58, s1->s2 = 0.30, s1->s0 = 0.12), and over-reuse without spec
# gatekeeping erodes a reviewed spec (s2->s0 = 0.18, s2->s1 = 0.34,
# s2->s2 = 0.48).
# Action u[1]=generate implementation and machine-checkable proof: the fast
# route out of unverified code (s0->s1 = 0.68, s0->s0 = 0.22); over-generating
# churns a checked implementation (s1->s0 = 0.34, s1->s1 = 0.46,
# s1->s2 = 0.20); from a reviewed spec it produces checked code while leaving
# the spec in place (s2->s1 = 0.44, s2->s2 = 0.46, s2->s0 = 0.10).
# Action u[2]=author and gatekeep reusable spec: heuristic spec-writing without
# an implementation risks spec drift from intent (s0->s0 = 0.58, s0->s2 = 0.26,
# s0->s1 = 0.16); reviewing checked code yields a spec but with spec-bug
# regression risk (s1->s2 = 0.34, s1->s0 = 0.36, s1->s1 = 0.30); maintaining and
# gatekeeping sustains a reviewed reusable spec (s2->s2 = 0.64, s2->s1 = 0.24,
# s2->s0 = 0.12).
B={
  (     (0.48, 0.12, 0.18),
    (0.4, 0.58, 0.34),
    (0.12, 0.3, 0.48) ),
  (     (0.22, 0.34, 0.1),
    (0.68, 0.46, 0.44),
    (0.1, 0.2, 0.46) ),
  (     (0.58, 0.36, 0.12),
    (0.16, 0.3, 0.24),
    (0.26, 0.34, 0.64) )
}

# C: log preferences favor a reviewed reusable specification: o[0] bug/spec gap
# < o[1] proof check succeeds < o[2] spec adopted and reviewed.
C={(-2.9, 0.4, 2.5)}

# D: start mostly in unverified AI-generated code (0.62), with 0.23 checked and
# 0.15 reviewed specs.
D={(0.62, 0.23, 0.15)}

# E: habit prior reflects AI-generation enthusiasm: teams ask for another
# implementation-plus-proof before investing in spec review.
E={(0.24, 0.52, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# observations [o0=bug or spec gap, o1=proof check succeeds, o2=spec adopted and reviewed]
# for hidden states [s0=unverified AI-generated code, s1=machine-checked implementation, s2=reviewed reusable specification].
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.9, 0.4, 2.5) substituted:
#   EU(u) = -2.9 q(o0|u) + 0.4 q(o1|u) + 2.5 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.24, 0.52, 0.24):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: generate-plus-proof is the fast route out of unverified code but
# churns checked implementations; reuse-and-prove fragments consolidates a
# checked implementation and extracts reusable interfaces while over-reuse can
# erode a reviewed spec; authoring and gatekeeping is the sustaining move on a
# reviewed spec and is risky from unverified code because spec gaps creep in.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M27.json
# and the manuscript table.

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

Spec-Led Verification Workflow v1.5 (v5 scholarship enrichment) - GNN representation of a16z Big Ideas 2027 idea M27 (Joachim Neu: "AI-native programming changes how we design and verify software (but leave more room for human programmers)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
