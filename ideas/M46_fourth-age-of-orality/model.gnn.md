# GNN Model: Voice-to-Writing Thought Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Voice-to-Writing Thought Loop

## ModelAnnotation

A compact categorical Active Inference model of the fourth age of orality in "We're entering the fourth age of orality". The decision maker is a thinker or writer choosing among dictating freely (u0), letting the machine compose (u1), and stepping back and editing (u2). Hidden states track whether thought is raw spoken thought (s0), machine-mediated writing (s1), or analytically distanced writing (s2), inferred from noisy oral (o0), machine-mediated (o1), and analytical (o2) signals. Preference C favors o2 over o1 over o0, and prior D starts mostly in spoken thought as voice-first writing spreads. The transition tensor makes the thought-loop move state-contingent: letting the machine compose turns spoken thought into machine-mediated writing, stepping back and editing turns machine-mediated writing into analytical distance, and dictating freely best sustains analytical distance once a literate mind has it (as the essay notes, Milton dictated Paradise Lost) while slipping back when thought is still raw. The expected policy therefore composes, edits, and then dictates from analytical distance, switching back to composition or editing when speech regresses; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: action u[0..2], next state, previous state
C[3,type=float]         # Log-preference vector over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current belief: s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation: o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal
u[1,type=int]           # Action: u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit
π[3,type=float]         # Policy over the three actions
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

# State semantics: s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing.
# Observation semantics (rows of A and entries of C): o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal.
# Action semantics (slices of B and entries of E): u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit.

# A[o, s] = P(o | s); rows are observations o[0..2], columns are hidden states s[0..2],
# and every column sums to 1. The readout is noisy because machine composition can mask
# analytical structure and oral looping can occasionally look structured.
A={
  (0.79, 0.13, 0.06),
  (0.14, 0.71, 0.19),
  (0.07, 0.16, 0.75)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Letting the machine compose (u1) is best from spoken thought, turning
# speech into machine-mediated writing; stepping back and editing (u2) is best from machine-mediated
# writing, producing analytical distance; dictating freely (u0) is best once analytical distance
# is established, sustaining it with 0.85 while smaller probabilities slip back toward speech.
# Using a move at the wrong stage is mostly ineffective or regressive.
B={
  ( (0.75, 0.35, 0.04),
    (0.20, 0.55, 0.11),
    (0.05, 0.10, 0.85) ),
  ( (0.40, 0.10, 0.10),
    (0.55, 0.65, 0.38),
    (0.05, 0.25, 0.52) ),
  ( (0.65, 0.05, 0.05),
    (0.28, 0.40, 0.38),
    (0.07, 0.55, 0.57) )
}

# C: log-preferences over observations o[0..2]; ordering is oral < machine-mediated < analytical.
C={(-1.8, 0.3, 1.5)}

# D: prior over initial hidden states s[0..2]; starts mostly in spoken thought as voice-first writing spreads.
D={(0.55, 0.25, 0.20)}

# E: habit prior over actions u[0..2]; leans toward voice-first dictation before composing or editing.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically
# distanced writing to o[0]=oral, o[1]=machine-mediated, o[2]=analytical signals, and B[u,s',s] =
# P(s_next | s_prev, u) for u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) ∝ exp( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Pragmatic value (expected utility over thought-form signals):
#   EU(u) = sum_o q(o | u) C[o], with C ordering o[2] > o[1] > o[0].
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16:
#   q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) / sum_v E[v] exp(gamma * neg-EFE(v)).
# Reading: EU pulls the thinker toward analytically distanced writing (s2, o2), while IG makes
# composing and editing informative when the current thought form is uncertain; the selected
# policy should let the machine compose from spoken thought, step back and edit from machine-
# mediated writing, and dictate freely once analytical distance is established, switching back
# when dictation or composition slips toward oral or machine-mediated output.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=12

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
num_timesteps: 12
gamma: 16.0

## Footer

Voice-to-Writing Thought Loop v2 - refined Active Inference GNN representation of a16z Big Ideas 2027 idea M46 (Tim Sullivan: "We’re entering the fourth age of orality").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
