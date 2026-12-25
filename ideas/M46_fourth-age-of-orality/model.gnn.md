# GNN Model: Voice-to-Writing Thought Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Voice-to-Writing Thought Loop

## ModelAnnotation

A compact categorical Active Inference model of the fourth age of orality in "We're entering the fourth age of orality". The essay is a cultural prediction about "we" rather than a named individual, so the decision maker is an illustrative voice-first writer or thinker standing in for the people who think out loud through the machine, choosing to dictate freely (u0), let the machine compose (u1), or step back and edit (u2). Hidden states track whether thought is raw spoken thought (s0), machine-mediated writing (s1), or analytically distanced writing (s2), inferred from noisy oral (o0), machine-mediated (o1), and analytical (o2) signals. C = (-1.9, 0.1, 1.9) prefers analytical distance over machine mediation over raw oral looping, and D = (0.66, 0.22, 0.12) starts mostly in spoken thought as voice-first writing spreads. The transition tensor is stage-matched: letting the machine compose turns spoken thought into machine-mediated writing, stepping back and editing converts machine-mediated writing into analytical distance (while over-editing slips back toward mediation), and dictating freely sustains analytical distance once a literate mind has it, as the essay notes Milton did, while looping orally when thought is still raw. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 4/3/5, trace u1,u2,u0,u2,u0,u2,u1,u2,u0,u0,u2,u1), opening by composing from spoken thought and switching between editing, free dictation, and composition as oral, machine-mediated, and analytical signals arrive; the rollout is distinct from the craft-loop model's trace. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2]=(oral, machine-mediated, analytical), columns s[0..2]=(spoken, machine-mediated, analytical)
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]: u[0]=dictate freely, u[1]=let machine compose, u[2]=step back and edit
C[3,type=float]         # Log-preference over observations o[0..2]: (-1.9, 0.1, 1.9)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: (0.66, 0.22, 0.12)
E[3,type=float]         # Habit prior over actions u[0..2]: (0.40, 0.36, 0.24)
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
# and every column sums to 1. Oral and machine-mediated signals are easily confused: spoken
# thought leaks into o1 with 0.26 and machine-mediated writing leaks into o0 with 0.22, while
# analytically distanced writing emits the preferred analytical signal o2 with 0.80.
A={
  (0.70, 0.22, 0.04),
  (0.26, 0.56, 0.16),
  (0.04, 0.22, 0.80)
}

# B[u, s_next, s_prev] = P(s_next | s_prev, u), stored as (action, next_state, previous_state).
# Within each action slice, rows are next states s[0..2] and columns are previous states s[0..2];
# every column sums to 1. Action slices encode the thought loop's levers:
#   u0 dictate freely: from s0 loops orally (stays s0 0.78, s1 0.16, s2 0.06); from s1 regresses
#      toward speech/s1 mix (s0 0.30, s1 0.58, s2 0.12); from s2 sustains analytical distance
#      0.80 with small slips to s1 0.15 and s0 0.05 (the literate Milton case).
#   u1 let the machine compose: from s0 converts speech to machine-mediated writing s1 0.62
#      (stays s0 0.30, s2 0.08); from s1 holds mediation s1 0.66 while producing structure s2 0.26;
#      from s2 turns writing into a fresh performance and pulls back toward mediation s1 0.42
#      (stays s2 0.48, s0 0.10).
#   u2 step back and edit: from s0 rarely creates analytical distance without mediation
#      (stays s0 0.68, s1 0.24, s2 0.08); from s1 converts to analytical distance s2 0.58
#      (s1 0.36, s0 0.06); from s2 over-edits and slips toward mediation s1 0.32 (s2 0.62, s0 0.06).
B={
  ( (0.78, 0.30, 0.05),
    (0.16, 0.58, 0.15),
    (0.06, 0.12, 0.80) ),
  ( (0.30, 0.08, 0.10),
    (0.62, 0.66, 0.42),
    (0.08, 0.26, 0.48) ),
  ( (0.68, 0.06, 0.06),
    (0.24, 0.36, 0.32),
    (0.08, 0.58, 0.62) )
}

# C: log-preferences over observations o[0..2]; ordering is oral < machine-mediated < analytical.
C={(-1.9, 0.1, 1.9)}

# D: prior over initial hidden states s[0..2]; starts mostly in spoken thought as voice-first writing spreads.
D={(0.66, 0.22, 0.12)}

# E: habit prior over actions u[0..2]; leans toward voice-first dictation before composing or editing.
E={(0.40, 0.36, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically
# distanced writing to o[0]=oral, o[1]=machine-mediated, o[2]=analytical signals, and B[u,s',s] =
# P(s_next | s_prev, u) for u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):
#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,
# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t
# and ⊙ is elementwise multiplication with the predicted next-state belief.
# Pragmatic value (expected utility over thought-form signals), substituting C=(-1.9, 0.1, 1.9):
#   EU(u) = sum_o q(o | u) C[o] = -1.9 q(o0|u) + 0.1 q(o1|u) + 1.9 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
# Policy posterior with policy precision gamma = 16 and E=(0.40, 0.36, 0.24):
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).
# Worked evaluation at the prior D=(0.66, 0.22, 0.12) (before the first sampled observation):
#   u0 dictate:   EU=-0.470, IG=0.272, neg-EFE=-0.198, q(pi=u0)=0.001
#   u1 compose:   EU=-0.001, IG=0.214, neg-EFE=0.213,  q(pi=u1)=0.847
#   u2 edit:      EU=-0.189, IG=0.320, neg-EFE=0.131,  q(pi=u2)=0.151
# At pure hidden states the neg-EFE argmax is stage-matched: u1 at s0 (-0.04 vs -0.51/-0.70),
# u2 at s1 (1.02 vs 0.05/0.51), and u0 at s2 (1.28 vs 1.07/0.85).
# Reading: composing is selected from spoken thought for pragmatic EU gain, not because it is the
# global information maximizer. On the 21x21 simplex grid u0 is IG-maximal at 126 points, u2 at
# 97, and u1 at only 8 (mean IG 0.23 for u1 versus 0.29 for u0 and 0.30 for u2); at the prior D
# u2 has higher IG (0.320) than u0 (0.272) and u1 (0.214), yet composing has the best neg-EFE
# because its EU is near zero rather than negative. Information gain is a modest secondary term
# that keeps editing attractive (q(pi=u2)=0.151 at D) while EU drives compose-to-edit-to-dictate.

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

Voice-to-Writing Thought Loop v3 - remediated Active Inference GNN representation of a16z Big Ideas 2027 idea M46 (Tim Sullivan: "We’re entering the fourth age of orality").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
