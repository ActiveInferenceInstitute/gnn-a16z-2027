# GNN Model: Self-Improving Harness

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Self-Improving Harness

## ModelAnnotation

An AI application team or harness controller chooses how to handle each workflow execution and its feedback: execute the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). Hidden states are s0 a fixed-logic application where mistakes repeat, s1 an eval-gated learning harness, and s2 a compounding system of intelligence. Observations are noisy workflow outcomes: o0 repeated failure and stagnation, o1 eval-gated improvement, and o2 compounding improvement, where manual patches at s0 mimic o1 and eval-gated gains at s1 can look like compounding o2. Preferences C = (-1.60, 0.05, 1.45) rank o2 above o1 above o0; prior D = (0.44, 0.36, 0.20) is deliberately mixed because manual patching and informal learning coexist with fixed logic, and habit E = (0.40, 0.32, 0.28) slightly favors simply executing the current harness. Transitions encode the essay's loop: plain execution locks in stagnation at s0 but harvests compounding reliability at s2, capturing outcomes builds evals and reusable methods but alone is less sticky at s2, and eval-gated adoption converts an eval harness strongly into compounding improvement while carrying regression risk when adopted with stale evals at s2. This is an illustrative 3x3x3 categorical POMDP, not an empirical application-performance model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system
s_prime[3,1,type=float] # Predicted next-state belief over the same three maturity states
o[3,1,type=int]         # Observation: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement
u[1,type=int]           # Action: u[0]=execute current harness, u[1]=capture failures and successes, u[2]=eval-gate and adopt a change
π[3,type=float]         # Policy over u[0..2]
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

# A[o,s] = P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# Outcome readouts are false-positive prone at each boundary: s0 (fixed logic)
# emits o1 0.28 when manual patches temporarily help and only 0.06 o2; s1
# (eval-gated harness) emits o2 0.42 because selective eval-gated gains look
# compounding; s2 (compounding system) still emits o0 0.10 and o1 0.22 under
# distribution shift. Rows: o[0]=repeated failure and stagnation,
# o[1]=eval-gated improvement, o[2]=compounding improvement.
# Columns: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system.
A={
  (0.66, 0.14, 0.10),
  (0.28, 0.44, 0.22),
  (0.06, 0.42, 0.68)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = execute workflow with current harness: locks in stagnation at s0
#   (s0 0.80, s1 0.14, s2 0.06); from s1 gives modest harvest without learning
#   (s1 0.58, s2 0.28, s0 0.14); at s2 harvests compounding reliability and cost
#   (s2 0.62, s1 0.30, s0 0.08).
# Action u[1] = capture failures and successes: the route out of fixed logic
#   (s1 0.58, s0 0.34, s2 0.08); from s1 strengthens evals and methods
#   (s1 0.54, s2 0.38, s0 0.08); at s2 ongoing capture supports compounding less
#   stickily because capture alone does not adopt changes (s2 0.52, s1 0.40, s0 0.08).
# Action u[2] = eval-gate and adopt a change: stalls without a live eval set at
#   s0 (s0 0.76, s1 0.18, s2 0.06); from s1 it converts gated learning more
#   strongly into compounding (s2 0.62, s1 0.32, s0 0.06); at s2 adopting
#   changes with stale evals carries regression risk (s1 0.44, s2 0.42, s0 0.14).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.80, 0.14, 0.08),
    (0.14, 0.58, 0.30),
    (0.06, 0.28, 0.62) ),
  ( (0.34, 0.08, 0.08),
    (0.58, 0.54, 0.40),
    (0.08, 0.38, 0.52) ),
  ( (0.76, 0.06, 0.14),
    (0.18, 0.32, 0.44),
    (0.06, 0.62, 0.42) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; stagnation is penalized,
# eval-gated improvement modestly positive, and compounding improvement most
# preferred.
C={(-1.60, 0.05, 1.45)}

# D: starts mixed because many current applications still rely on fixed logic
# while informal manual learning and patches create plausible partial progress.
D={(0.44, 0.36, 0.20)}

# E: habit prior slightly favors executing the current harness over investing
# effort in capture and eval-gated adoption.
E={(0.40, 0.32, 0.28)}

## Equations

# Generative model over the self-improving harness:
#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}
#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}
#   u_t in {u0 execute current harness, u1 capture failures/successes, u2 eval-gate and adopt}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    Capturing outcomes u1 builds evals and methods out of fixed logic but does not
#    itself adopt changes; eval-gated adoption u2 converts an eval harness strongly
#    into compounding improvement (s2 0.62) but risks regression at s2 with stale
#    evals; execution u0 harvests s2 but locks in s0.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Manual patches can produce o1 at s0 and selective eval-gated gains can
#    produce o2 at s1, so compounding maturity must be inferred over time.
#
# 3. Pragmatic term, expected utility of compounding improvement with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.60 q(o0 | u) + 0.05 q(o1 | u) + 1.45 q(o2 | u).
#    Repeated stagnation is costly; durable compounding improvement is most valued.
#
# 4. Epistemic term, expected state information gain about harness maturity:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Transitions that spread probability across fixed,
#    eval-gated, and compounding states yield information about true maturity.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.40, 0.32, 0.28), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a fixed-logic belief favors capturing feedback u1,
# an eval-gated belief favors eval-gated adoption u2, and a compounding belief
# favors executing the harness u0; adoption carries regression risk at s2.
# Exact t=0/t=1 worked values are generated from these committed parameters in
# evidence/worked_examples/M06.json and the manuscript table, not hand-copied here.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=20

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
num_timesteps: 20

## Footer

Self-Improving Harness v5 - GNN representation of a16z Big Ideas 2027 idea M06 (Fabrizio Serafini, Apps: "AI applications will become self-improving harnesses").
v5.0.0 scholarship enrichment: capture alone is now less sticky at compounding maturity while live eval-gated adoption converts an eval harness more strongly into compounding improvement.
Illustrative 3x3x3 categorical POMDP; not an empirical application-performance model.

## Signature

pending
