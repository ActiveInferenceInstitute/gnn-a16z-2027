# GNN Model: Self-Improving Harness

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Self-Improving Harness

## ModelAnnotation

An AI application team or harness controller chooses how to handle each workflow execution and its feedback: run the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). The hidden state s is harness maturity: s0 a fixed-logic application, s1 an eval-gated learning harness, s2 a compounding system of intelligence. Observations o are noisy readouts of improvement - o0 repeated failure and stagnation, o1 eval-gated improvement, o2 compounding improvement - so the controller must infer whether the harness is actually learning or merely executing before spending effort on capture or adoption. C prefers o2 to o1 to o0, so pragmatic value rewards compounding improvement, while expected state information gain rewards feedback capture while maturity is ambiguous because capture is what makes stagnation and learning distinguishable. B encodes the essay's loop: executing fixed logic keeps a fixed-logic application stuck, capturing failures and successes is what moves it into eval-gated learning, eval-gated adoption converts that learning into compounding improvement, and at s2 plain execution is the productive action that harvests the compounding harness. Adopting changes without fresh evals is penalized because it can destabilize a compounding system and send it back to eval-gated learning. This is an illustrative 3x3x3 categorical POMDP formalizing the improvement-loop decision structure of the essay, not an empirical application-performance model.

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

# A: noisy readout of the application's harness maturity; rows are observations,
# columns are hidden states, and every column sums to 1.
# Rows: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement.
# Columns: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system.
A={
  (0.78, 0.11, 0.11),
  (0.11, 0.78, 0.11),
  (0.11, 0.11, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = execute workflow with current harness: preserves whatever maturity
#   exists, so it locks in stagnation in s0 and harvests a compounding system in s2.
# Action u[1] = capture failures and successes: the only action that moves fixed
#   logic into eval-gated learning, and useful but not decisive once evals exist.
# Action u[2] = eval-gate and adopt a change: stalls without evals, converts an
#   eval-gated harness into compounding improvement, and at s2 carries regression
#   risk when changes are adopted without fresh evidence.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.88, 0.16, 0.03),
    (0.10, 0.46, 0.21),
    (0.02, 0.38, 0.76) ),
  ( (0.32, 0.27, 0.20),
    (0.65, 0.20, 0.46),
    (0.03, 0.53, 0.34) ),
  ( (0.86, 0.05, 0.10),
    (0.12, 0.41, 0.35),
    (0.02, 0.54, 0.55) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# repeated failure and stagnation is least preferred, compounding improvement most.
C={(-1.30, 0.10, 1.15)}

# D: start mostly fixed-logic, as most current AI applications rely on prompts, skill
# files, and fixed logic, with residual uncertainty about informal learning.
D={(0.75, 0.18, 0.07)}

# E: habit prior tilted toward simply executing the workflow with the current harness.
E={(0.41, 0.29, 0.30)}

## Equations

# Generative model over the self-improving harness:
#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}
#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}
#   u_t in {u0 execute, u1 capture feedback, u2 eval-gate and adopt}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
#    A repeated failure after an adopted change moves belief back from s2 toward s1 and
#    re-opens capture and eval-gating before the next adoption.
#
# 3. Pragmatic term, expected utility of compounding improvement:
#    EU(u) = sum_o q(o | u) C[o] = -1.30 q(o0|u) + 0.10 q(o1|u) + 1.15 q(o2|u).
#
# 4. Epistemic term, expected state information gain about harness maturity:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    Capturing outcomes is informative in a fixed-logic application because its result
#    separates stagnation from genuine learning, which is what eval-gated adoption needs.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).
#
# Reading: capture failures and successes while the application is fixed-logic or its
# maturity is ambiguous, eval-gate and adopt once a live eval harness exists, and simply
# execute at s2 to harvest a compounding system; adoption keeps a residual share at s2
# because its expected free energy stays within a small margin of execution.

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

Self-Improving Harness v2 - GNN representation of a16z Big Ideas 2027 idea M06 (Fabrizio Serafini, Apps: "AI applications will become self-improving harnesses").
v2 Active Inference refinement: state-contingent execute/capture/adopt policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical application-performance model.

## Signature

pending
