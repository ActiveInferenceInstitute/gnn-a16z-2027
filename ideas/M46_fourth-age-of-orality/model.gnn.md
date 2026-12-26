# GNN Model: Voice-to-Writing Thought Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Voice-to-Writing Thought Loop

## ModelAnnotation

An illustrative voice-first writer or thinker, standing in for the 'we' in the essay's fourth-age-of-orality prediction, chooses whether to dictate freely (u[0]), let the machine compose (u[1]), or step back and edit (u[2]) while the thought's literate form is hidden. Hidden states are spoken thought s[0] with additive, redundant, looping dictation reminiscent of Ong's oral cultures, machine-mediated writing s[1] in which the model absorbs the written record and composes a fresh formulaic performance, and analytically distanced writing s[2] where step-back literate discipline makes thought sharper and more crystalline; observations o[0] oral signal, o[1] machine-mediated signal, and o[2] analytical signal are noisy because spoken thought can transcribe as composed, machine composition sounds spontaneous like speech, and analytical writing can retain conversational cadence. In this v5 refinement A sharpens those readouts: spoken thought is more clearly oral (o0 0.54, transcript-like o1 0.34, structured o2 0.12), machine-mediated writing more clearly formulaic mediation (o1 0.64, oral-sounding o0 0.28, analytic-looking o2 0.08), and analytically distanced writing cleaner (o2 0.82, mediation o1 0.16, oral o0 0.02). C=(-1.8, 0.4, 2.3) ranks analytical signal over machine-mediated signal over raw oral signal, D=(0.68, 0.20, 0.12) starts mostly in spoken thought as people prompt and write by voice, and E=(0.42, 0.36, 0.22) carries the voice-first habit of dictating before editing. B gives each move specific oral/literate side effects: dictating loops raw speech, re-oralizes mediated writing, and sustains analytical distance for a literate mind (the essay's Milton point); machine composition turns speech into mediation but flattens analytical voice; editing converts mediated writing into analytical distance but over-editing re-flattens finished work toward mediation. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal; s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-1.8, 0.4, 2.3)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.68, 0.2, 0.12)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.42, 0.36, 0.22)
s[3,1,type=float]       # Current belief q(s): s[0]=spoken thought (additive, redundant, looping dictation; primary-orality-like oral stream); s[1]=machine-mediated writing (machine absorbs spoken loop and composes from written record/formulas; fresh performance); s[2]=analytically distanced writing (step-back distance; sharper, more crystalline literate thought)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=oral signal (raw looping speech, additive repetition, formulaic oral performance); o[1]=machine-mediated signal (machine-composed performance from formulas, mixing speech and writing); o[2]=analytical signal (step-back distance, structure, literate precision)
u[1,type=int]           # Chosen action: u[0]=dictate freely (loops oral s0; re-oralizes mediated writing; sustains analytical distance for a literate mind, Milton case); u[1]=let the machine compose (turns speech into machine-mediated writing; flattens analytical voice back toward formulaic mediation); u[2]=step back and edit (converts machine-mediated writing into analytical distance; over-editing re-flattens finished work)
π[3,type=float]         # Policy posterior over actions u[0], u[1], u[2]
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Oral/literate asymmetries (v5 refinement):
#   spoken thought s0 emits oral o0 0.54, but a transcript can read as composed o1 0.34 or even structured o2 0.12;
#   machine-mediated s1 sounds spontaneous/oral o0 0.28 and formulaic mediated o1 0.64, while absorbed print rarely reads as analytic o2 0.08;
#   analytical s2 emits analytical o2 0.82, with conversational cadence reading as oral o0 0.02 and mediation o1 0.16.
A={
  (0.54, 0.28, 0.02),
  (0.34, 0.64, 0.16),
  (0.12, 0.08, 0.82)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 dictate freely: from spoken thought s0 loops orally (s0 0.72, s1 0.20, s2 0.08); from machine-mediated s1
#   re-oralizes toward s0 0.34/s1 0.50 (s2 0.16); from analytical s2 sustains literate distance while talking
#   (s2 0.76, s1 0.16, s0 0.08; Milton's dictated Paradise Lost).
# u1 let the machine compose: from s0 converts speech to machine-mediated s1 0.60 (s0 0.24, s2 0.16); from s1
#   sustains formulaic mediation s1 0.58 with some structure s2 0.26 (s0 0.16); from analytical s2 flattens
#   crystalline voice back toward mediation s1 0.48 (s2 0.42, s0 0.10).
# u2 step back and edit: from raw spoken s0 rarely creates distance without mediation (stays s0 0.56, s1 0.32,
#   s2 0.12); from machine-mediated s1 converts to analytical distance s2 0.58 (s1 0.34, s0 0.08); from s2
#   over-editing re-flattens finished writing toward mediation s1 0.42 (s2 0.50, s0 0.08).
B={
  ( (0.72, 0.34, 0.08),
    (0.20, 0.50, 0.16),
    (0.08, 0.16, 0.76) ),
  ( (0.24, 0.16, 0.10),
    (0.60, 0.58, 0.48),
    (0.16, 0.26, 0.42) ),
  ( (0.56, 0.08, 0.08),
    (0.32, 0.34, 0.42),
    (0.12, 0.58, 0.50) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-1.80, 0.40, 2.30}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.68, 0.20, 0.12}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.42, 0.36, 0.22}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-1.80, 0.40, 2.30), D=(0.68, 0.20, 0.12), E=(0.42, 0.36, 0.22):
#   EU(u) = sum_o q(o | u) C[o] = -1.8 q(o0|u) + 0.4 q(o1|u) + 2.3 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: dictating freely loops raw oral thought and cannot create literate distance by itself, letting the machine compose converts speech into machine-mediated writing whose fresh performances still need step-back discipline, and stepping back to edit converts mediated writing into analytical distance while preserving that distance under free dictation only for an already-literate mind.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M46.json
# and the manuscript table; they are not hand-copied into this model file.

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

Voice-to-Writing Thought Loop v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M46 (Tim Sullivan: "We’re entering the fourth age of orality").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
