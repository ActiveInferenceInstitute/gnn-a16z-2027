# GNN Model: Revision-History Talent Signal

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Revision-History Talent Signal

## ModelAnnotation

A compact categorical Active Inference model of the revision-history thesis in "The hiring signal is in the edit history". The decision maker is a recruiter or hiring manager choosing how to evaluate a candidate when AI can produce a polished memo or prototype for anyone. Hidden state s tracks what the evaluation has revealed about process: a polished output with opaque process (s0), revision behavior observed under a flawed-answer exercise (s1), or verified intervention judgment where edit history shows where to intervene and what to interrogate (s2). Observations o are noisy readouts of evaluation: the finished product only (o0), revision moves and rationale (o1), and confirmed intervention judgment (o2). Actions u are judge the finished artifact (u0), run a revision interview around a plausible AI-generated answer with a consequential flaw (u1), and center the candidate's revision history in the hiring decision (u2). The preference vector C favors verified intervention judgment over observed revisions over the finished product alone, and D starts with most mass on the opaque-process state. The model is an illustrative decision architecture, not an empirical forecast or a validated hiring test.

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

# A: noisy readout of what evaluation has revealed about process; columns are P(o | s) and sum to 1.
A={
  (0.84, 0.15, 0.04),
  (0.12, 0.71, 0.14),
  (0.04, 0.14, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = judge finished artifact, action 1 = run revision interview, action 2 = center revision history.
B={
  ( (0.84, 0.42, 0.17),
    (0.12, 0.48, 0.35),
    (0.04, 0.10, 0.48) ),
  ( (0.19, 0.05, 0.04),
    (0.68, 0.64, 0.40),
    (0.13, 0.31, 0.56) ),
  ( (0.22, 0.04, 0.02),
    (0.48, 0.28, 0.17),
    (0.30, 0.68, 0.81) )
}

# C: log preferences that favor verified intervention judgment: o0 < o1 < o2.
C={(-2.2, 0.35, 2.45)}

# D: start with most mass on polished output with opaque process.
D={(0.70, 0.22, 0.08)}

# E: habit prior tilted toward judging finished artifacts.
E={(0.56, 0.30, 0.14)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes the evaluation path: the revision interview (u1) surfaces revision moves, and centering revision history (u2) converts them into verified intervention judgment.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=9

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
num_timesteps: 9

## Footer

Revision-History Talent Signal v1 - GNN representation of a16z Big Ideas 2027 idea M36 (Charlie Keinath: "The hiring signal is in the edit history").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
