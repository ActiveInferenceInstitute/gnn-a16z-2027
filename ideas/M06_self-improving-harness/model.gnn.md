# GNN Model: Self-Improving Harness

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Self-Improving Harness

## ModelAnnotation

A categorical Active Inference model of Fabrizio Serafini's "AI applications will become self-improving harnesses" thesis in which an application combines agents, tools, and evals to both complete a workflow and improve how that workflow gets done over time. The decision maker is an AI application team or harness controller who must infer the application's true maturity from noisy workflow outcomes while choosing how to execute and improve. Hidden states are s[0]=fixed-logic application, s[1]=eval-gated learning harness, and s[2]=compounding system of intelligence; observations are o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, and o[2]=compounding improvement. Actions are u[0]=execute workflow with current harness, u[1]=capture failures and successes as evals and reusable methods, and u[2]=eval-gate and adopt a change. C={(-2.0, 0.2, 2.4)} prefers compounding improvement over eval-gated improvement over repeated failure, while D starts mostly fixed-logic with residual uncertainty about informal learning. The adaptive policy captures failures and successes when the application is fixed-logic or maturity is uncertain, adopts eval-gated changes once a live eval harness exists, and executes with the current harness to harvest a compounding system, switching back to capture or adoption if outcomes stagnate. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0]=repeated failure/stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement; columns s[0..2]
B[3,3,3,type=float]     # Transition P(s' | s, u): slices u[0]=execute current harness, u[1]=capture failures/successes, u[2]=eval-gate/adopt change; rows s', columns s
C[3,type=float]         # Log-preference over observations: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement
D[3,1,type=float]       # Prior over hidden states: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system of intelligence
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Predicted belief over next hidden state s'[0..2]
o[3,1,type=int]         # Observation index: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement
u[1,type=int]           # Chosen action index: u[0]=execute current harness, u[1]=capture failures/successes, u[2]=eval-gate/adopt change
π[3,type=float]         # Policy posterior over the three actions u[0..2]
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

# A: P(o | s); rows are observations o[0..2], columns are hidden states s[0..2].
# o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement.
# s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system of intelligence.
# Columns sum to 1; noisy workflow outcomes and eval coverage make maturity readouts imperfect.
A={
  (0.74, 0.17, 0.06),
  (0.19, 0.64, 0.20),
  (0.07, 0.19, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0]=execute workflow with current harness: keeps a fixed-logic application
#   stuck, partially maintains a learning harness, and preserves a compounding
#   system of intelligence best.
# u[1]=capture failures and successes as regression tests, evals, and reusable
#   methods: moves a fixed-logic application strongly into eval-gated learning.
# u[2]=eval-gate and adopt a change: stalls without evals, converts a learning
#   harness strongly into compounding improvement, and carries regression risk
#   when changes are adopted from an already compounding system.
B={
  ( (0.75, 0.20, 0.02),
    (0.20, 0.68, 0.10),
    (0.05, 0.12, 0.88) ),
  ( (0.15, 0.08, 0.05),
    (0.65, 0.62, 0.28),
    (0.20, 0.30, 0.67) ),
  ( (0.55, 0.06, 0.10),
    (0.38, 0.24, 0.28),
    (0.07, 0.70, 0.62) )
}

# C: log preferences that favor compounding self-improvement: o[2] > o[1] > o[0].
C={(-2.0, 0.2, 2.4)}

# D: start mostly fixed-logic, as most current AI applications rely on prompts
# and fixed logic, with residual uncertainty about informal learning.
D={(0.68, 0.23, 0.09)}

# E: habit prior tilted toward simply executing the workflow with the current harness.
E={(0.44, 0.31, 0.25)}

## Equations

# Generative model over hidden harness maturity s in {s[0]=fixed-logic application,
# s[1]=eval-gated learning harness, s[2]=compounding system of intelligence},
# observations o in {o[0]=repeated failure and stagnation, o[1]=eval-gated improvement,
# o[2]=compounding improvement}, and actions u in {u[0]=execute workflow with current harness,
# u[1]=capture failures and successes, u[2]=eval-gate and adopt a change}.
# A[o,s] = P(o | s); B[u,s',s] = P(s' | s,u) with action slices, rows s', columns s.
#
# 1. Prediction from current belief q(s):
#      q(s' | u) = B[u] q(s) = sum_s B[u,s',s] q(s)
#      q(o | u)  = A q(s')  = sum_{s'} A[o,s'] q(s' | u)
# 2. Bayesian belief update after observing workflow accuracy, latency, or cost o_t:
#      q(s_t) proportional to P(o_t | s_t) * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    normalized over s_t, because harness maturity is not directly observed.
# 3. Pragmatic value (expected utility) of action u:
#      EU(u) = sum_o q(o | u) C[o], with C[o[2]] > C[o[1]] > C[o[0]].
# 4. Epistemic value (expected state information gain) of action u:
#      IG(u) = I(S'; O | u) = sum_{s'} sum_o q(s' | u) A[o,s'] log(A[o,s'] / q(o | u)).
#    Capturing failures and successes spreads predicted maturity states and creates
#    new evals, so it is informative when the harness stage is ambiguous.
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#      neg-EFE(u) = EU(u) + IG(u)
#    where EU(u) is the pragmatic term and IG(u) is the epistemic term.
# 6. Policy posterior and action selection with policy precision gamma = 16:
#      q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)),   u_t ~ q(pi).
# The adaptive policy captures failures when the application is fixed-logic or
# uncertain, adopts eval-gated changes once learning is gated, and executes with
# the current harness to harvest compounding improvement.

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
Refined for v2 Active Inference with state-contingent execution, feedback-capture, and eval-gated adoption dynamics.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
