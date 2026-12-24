# GNN Model: Self-Improving Harness

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Self-Improving Harness

## ModelAnnotation

A compact categorical Active Inference model of Fabrizio Serafini's "AI applications will become self-improving harnesses" thesis, in which an application combines agents, tools, and evals to both complete a workflow and improve how that workflow gets done over time. The decision maker is an AI application team or harness controller choosing how to handle each workflow execution and its feedback. Hidden state s tracks harness maturity: a fixed-logic application (s0), an eval-gated learning harness (s1), or a compounding system of intelligence (s2). Observations o are noisy readouts of improvement: repeated failure and stagnation (o0), eval-gated improvement (o1), and compounding improvement (o2). Actions u are executing with the fixed harness (u0), capturing failures and successes as evals and reusable methods (u1), and eval-gating and adopting a change (u2). The preference vector C favors compounding improvement (o2 over o1 over o0), and D starts the application mostly in the fixed-logic state. The model is an illustrative decision architecture, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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

# A: noisy readout of the application's harness maturity; columns sum to 1.
A={
  (0.74, 0.16, 0.05),
  (0.20, 0.66, 0.20),
  (0.06, 0.18, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = execute with fixed harness, action 1 = capture failures and successes
# as evals and reusable methods, action 2 = eval-gate and adopt a change.
B={
  ( (0.82, 0.25, 0.06),
    (0.13, 0.65, 0.24),
    (0.05, 0.10, 0.70) ),
  ( (0.42, 0.10, 0.03),
    (0.48, 0.70, 0.22),
    (0.10, 0.20, 0.75) ),
  ( (0.38, 0.06, 0.02),
    (0.42, 0.34, 0.13),
    (0.20, 0.60, 0.85) )
}

# C: log preferences that favor compounding self-improvement: o0 < o1 < o2.
C={(-2.0, 0.2, 2.4)}

# D: start mostly fixed-logic, as most current AI applications rely on prompts and fixed logic.
D={(0.70, 0.22, 0.08)}

# E: habit prior tilted toward simply executing the workflow with the fixed harness.
E={(0.50, 0.30, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B encodes that fixed execution preserves the status quo, capturing failures and
# successes builds eval-gated learning, and eval-gated adoption compounds improvement.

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

Self-Improving Harness v1 - GNN representation of a16z Big Ideas 2027 idea M06 (Fabrizio Serafini, Apps: "AI applications will become self-improving harnesses").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
