# GNN Model: Self-Improving Harness

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Self-Improving Harness

## ModelAnnotation

An AI application team or harness controller chooses how to handle each workflow execution and its feedback: execute the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). The hidden state is harness maturity: s0 a fixed-logic application where mistakes repeat, s1 an eval-gated learning harness, and s2 a compounding system of intelligence. Observations are noisy workflow outcomes - repeated failure and stagnation (o0), eval-gated improvement (o1), or compounding improvement (o2) - so the controller cannot directly see whether feedback is actually compounding. C = (-1.35, 0.12, 1.18) ranks o2 above o1 above o0; B encodes the essay's loop: plain execution locks stagnation in at s0 (0.84) but harvests a compounding harness at s2 (0.72), capture converts failures into regression tests and successes into reusable methods from s0 (0.60 to s1), and eval-gated adoption is tested against the live eval set before adoption so it converts s1 into s2 (0.60) while adoption at s2 without fresh evidence carries regression risk (slips to s1 0.36, s0 0.12). D = (0.72, 0.20, 0.08) starts mostly fixed-logic because most current AI applications rely on prompts, skill files, and fixed logic, and E = (0.38, 0.32, 0.30) is slightly tilted toward plain execution. The intended policy is a minimal horizon-1 Active Inference policy that captures feedback while fixed-logic, eval-gates and adopts once a live eval harness is believed, and executes to harvest a compounding system at maturity. This is an illustrative 3x3x3 categorical POMDP formalizing the improvement-loop decision structure of the essay, not an empirical application-performance model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system
s_prime[3,1,type=float] # Predicted next-state belief over the same three maturity stages
o[3,1,type=int]         # Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement
u[1,type=int]           # Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt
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

# A[o,s] = P(o | s); rows are observations o[0..2], columns are hidden states
# s[0..2], and every column sums to 1. Workflow outcomes are asymmetric: s0
# (fixed logic) reads repeated failure/stagnation 0.78 with 0.17 leakage to
# apparent eval-gated improvement when someone manually patches the app; s1
# (eval-gated harness) reads o1 0.54 but eval-gated gains can look like
# compounding o2 (0.30); s2 (compounding) reads o2 0.76 with 0.18 leakage to
# eval-gated improvement.
# Rows: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement.
# Columns: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system.
A={
  (0.78, 0.16, 0.06),
  (0.17, 0.54, 0.18),
  (0.05, 0.30, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = execute workflow with current harness: preserves maturity, so it
#   locks in stagnation at s0 (0.84, s1 0.12, s2 0.04), harvests some eval-gated
#   gains at s1 (s1 0.54, s2 0.32, s0 0.14), and harvests compounding at s2
#   (s2 0.72, s1 0.22, s0 0.06).
# Action u[1] = capture failures and successes: the route out of fixed logic
#   (s0 to s1 0.60, s0 0.34, s2 0.06); from s1 it strengthens evals/methods
#   (s1 0.56, s2 0.34, s0 0.10); at s2 it supports compounding (s2 0.64,
#   s1 0.28, s0 0.08).
# Action u[2] = eval-gate and adopt a change: stalls without evals (s0 0.82,
#   s1 0.14, s2 0.04); from s1 it converts learning into compounding (s2 0.60,
#   s1 0.32, s0 0.08); at s2 adopting changes without fresh evidence carries
#   regression risk (s1 0.36, s0 0.12, s2 0.52).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.84, 0.14, 0.06),
    (0.12, 0.54, 0.22),
    (0.04, 0.32, 0.72) ),
  ( (0.34, 0.10, 0.08),
    (0.60, 0.56, 0.28),
    (0.06, 0.34, 0.64) ),
  ( (0.82, 0.08, 0.12),
    (0.14, 0.32, 0.36),
    (0.04, 0.60, 0.52) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# repeated failure and stagnation is least preferred, compounding improvement most.
C={(-1.35, 0.12, 1.18)}

# D: today most AI applications rely on prompts, skill files, and fixed logic,
# with residual uncertainty about informal learning already underway.
D={(0.72, 0.20, 0.08)}

# E: habit prior tilted slightly toward simply executing the current harness.
E={(0.38, 0.32, 0.30)}

## Equations

# Generative model over the self-improving harness:
#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}
#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}
#   u_t in {u0 execute, u1 capture feedback, u2 eval-gate and adopt}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), with A[o, :] giving
#    the likelihood over hidden states and every column of A summing to 1.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A repeated failure after an adopted change moves belief back from s2 toward
#    s1 and re-opens capture and eval-gating before the next adoption.
#
# 3. Pragmatic term, expected utility of compounding improvement, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -1.35 q(o0|u) + 0.12 q(o1|u) + 1.18 q(o2|u).
#
# 4. Epistemic term, expected state information gain about harness maturity:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. At pure s0 capture is IG-best (0.226 vs 0.158 for u2 and
#    0.148 for execution); across the simplex adoption is IG-maximal on 143 of
#    231 points and execution on 82, because transitions from uncertain beliefs
#    separate stagnation, eval-gated improvement, and compounding.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.38, 0.32, 0.30), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o0 and posterior
# q0 = sigma(log A[o0,:] + log D) = (0.9385, 0.0535, 0.0080):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.796, 0.143, 0.060)  (0.648, 0.224, 0.129)  -0.696  0.184  -0.512   0.000
#   u1       (0.325, 0.595, 0.080)  (0.354, 0.391, 0.255)  -0.129  0.231   0.102   1.000
#   u2       (0.775, 0.151, 0.074)  (0.633, 0.227, 0.140)  -0.662  0.202  -0.460   0.000
# The policy chooses capture u1 at t=0 because it is both EU-best and IG-best
# from a fixed-logic belief.
#
# Reading: capture failures and successes (u1) while s0 is believed, eval-gate
# and adopt (u2) while s1 dominates, and execute the compounding harness (u0)
# while s2 dominates. On the 21x21 simplex the EFE-optimal counts are u0=30,
# u1=140, u2=61 (of 231), and IG-maximal counts are u0=82, u1=6, u2=143.
# Pure-state policy is sharp: p(u1|s0)=1.000, p(u2|s1)=0.915, p(u0|s2)=0.660
# vs 0.273 for capture; at s2 adoption has the highest raw IG (0.227) but
# execution wins on EU (0.589 vs 0.515 for capture and 0.392 for adoption).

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

Self-Improving Harness v3 - GNN representation of a16z Big Ideas 2027 idea M06 (Fabrizio Serafini, Apps: "AI applications will become self-improving harnesses").
v3 remediation: distinct execute/capture/adopt transition geometry, idea-specific outcome noise, seeds 0-4 robust state-contingent policy, and verified narrative-math alignment (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical application-performance model.

## Signature

pending
