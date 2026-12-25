# GNN Model: Spec-Led Verification Workflow

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Spec-Led Verification Workflow

## ModelAnnotation

A compact categorical Active Inference model of the AI-native verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". The decision maker is a software team lead choosing how a component is specified, implemented, and verified in an AI-native workflow. Hidden state s tracks the workflow posture: unverified AI-generated code (s[0]), a machine-checked implementation (s[1]), and a reviewed reusable specification serving as ground truth (s[2]). Observations o are noisy readouts of verification status: a bug or spec gap (o[0]), a proof check succeeding (o[1]), and a spec adopted and reviewed (o[2]). Actions u are ship AI-written code unverified (u[0]), generate an implementation and machine-checkable proof (u[1]), and author and gatekeep a reusable specification (u[2]). The preference vector C ranks a reviewed reusable specification above a checked proof above an unverified bug or spec gap (o[0] < o[1] < o[2]), and the prior D starts mostly in unverified code under AI-multiplied code volume. Inference is required because defects, successful proof checks, and spec adoption are noisy indicators of whether verification actually happened. The designed adaptive policy generates proofs when code is unverified, authors and gatekeeps the reusable spec when only a checked implementation exists, and keeps generating proofs from the reviewed spec to preserve verification rather than slipping back into unverified shipping. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action, next state, previous state
C[3,type=float]         # Log-preference over o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed
D[3,1,type=float]       # Prior over s[0]=unverified AI code, s[1]=machine-checked implementation, s[2]=reviewed reusable spec
E[3,type=float]         # Habit prior over u[0]=ship unverified, u[1]=generate implementation and proof, u[2]=author and gatekeep spec
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0..2]
u[1,type=int]           # Chosen action index u[0..2]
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

# A: noisy readout of verification status; columns are P(o|s) and sum to 1.
# Hidden states: s[0]=unverified AI-generated code, s[1]=machine-checked
# implementation, s[2]=reviewed reusable specification.
# Observations: o[0]=bug or spec gap, o[1]=proof check succeeds,
# o[2]=spec adopted and reviewed.
A={
  (0.78, 0.10, 0.08),
  (0.14, 0.72, 0.16),
  (0.08, 0.18, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=ship AI-written code unverified: keeps unverified code unsound,
# erodes checked implementations, and lets reviewed specs slip back into slop.
# Action u[1]=generate implementation and machine-checkable proof: moves
# unverified code into the machine-checked state and, grounded in a reviewed spec,
# sustains verification while occasionally dropping to checked-only posture.
# Action u[2]=author and gatekeep reusable spec: turns a checked implementation
# into a reviewed reusable ground truth; speculative spec churn from an already
# reviewed spec is less productive.
B={
  ( (0.82, 0.30, 0.55),
    (0.12, 0.64, 0.30),
    (0.06, 0.06, 0.15) ),
  ( (0.14, 0.10, 0.04),
    (0.78, 0.70, 0.24),
    (0.08, 0.20, 0.72) ),
  ( (0.42, 0.08, 0.10),
    (0.30, 0.12, 0.36),
    (0.28, 0.80, 0.54) )
}

# C: log preferences favor reviewed reusable specs: o[0] bug/spec gap < o[1]
# proof check succeeds < o[2] spec adopted and reviewed.
C={(-2.6, 0.3, 2.2)}

# D: start mostly in unverified AI-generated code under code-volume pressure.
D={(0.64, 0.20, 0.16)}

# E: habit prior leans toward generating proofs as the pressure to verify rises.
E={(0.30, 0.40, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=bug or spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed,
# and s[0]=unverified AI code, s[1]=machine-checked implementation,
# s[2]=reviewed reusable specification.
# Prediction: q(s') = B[u] q(s) for u in {ship unverified, generate implementation
# and proof, author and gatekeep reusable spec}; q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of observed verification status):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about verification posture s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Proof generation is pragmatic in the unverified
# state, spec authoring is pragmatic when only a checked implementation exists, and
# proof generation grounded in a reviewed spec sustains the best posture; IG rewards
# checks that reveal whether a proof or a spec is the missing piece.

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

Spec-Led Verification Workflow v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M27 (Joachim Neu: "AI-native programming changes how we design and verify software (but leave more room for human programmers)").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
