# GNN Model: Taste-Details Craft Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Taste-Details Craft Loop

## ModelAnnotation

An AI-assisted maker chooses whether to accept and ship the current draft (u[0]), push the model out of its averaged-out default register (u[1]), or carve and finish details (u[2]) while the draft's craft stage is hidden. Hidden states are default AI output s[0] in the model's averaged-out register, details in progress s[1] as the maker sweats specific choices and personal quirks, and crafted work s[2] with lapidary finish and discernment; observations o[0] slop signal, o[1] iteration signal, and o[2] finished craft signal are asymmetrically noisy because polished default output can look iterated or even finished at first glance, mid-push drafts can look like slop, and finished craft can still carry a stray machine tell. In this v5 refinement C=(-2.15, 0.30, 2.55) sharpens the stakes: slop is more costly, finished craft more valuable, and visible iteration carries a small positive value, matching the essay's claim that 2027 works will be judged extraordinary and tasteful rather than merely adequate. D=(0.62, 0.26, 0.12) starts mostly in the default register because AI-assisted making begins with the model's averaged-out voice, and E=(0.48, 0.30, 0.22) carries the easy vibe-coding habit of accepting output. B encodes specific craft-loop mechanics: shipping locks default output or freezes a half-finished draft and starts a new default draft after crafted work; pushing converts default output to details in progress but thrashes mid-drafts and over-pushes finished pieces; carving converts progress into crafted work but merely polishes a generic base or over-carves a finished piece. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal; s[0]=default AI output, s[1]=details in progress, s[2]=crafted work
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-2.15, 0.3, 2.55)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.62, 0.26, 0.12)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.48, 0.3, 0.22)
s[3,1,type=float]       # Current belief q(s): s[0]=default AI output (averaged-out register, generic roboticized sheen, slop or slick slop); s[1]=details in progress (creator pushing out of default, adding specific choices and quirks); s[2]=crafted work (lapidary finish, deliberate details and personal quirks reading as discernment)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=slop signal (machine tells, aesthetic sameness, generic default choices, or awkward mid-push draft); o[1]=iteration signal (emerging deliberate choices and partial refinement, not yet finished craft); o[2]=finished craft signal (tasteful, intentional, professional work with personal quirks)
u[1,type=int]           # Chosen action: u[0]=accept and ship current draft (ships crafted work and starts next draft; locks generic slop or half-finished draft); u[1]=push model out of default (moves default to details in progress; repeated pushing thrashes, over-pushes finished work); u[2]=carve and finish details (converts progress to crafted work; ineffective on default base, over-carving degrades finish)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Craft-specific asymmetries:
#   default output s0 reads as slop o0 0.60, but model polish can fake iteration o1 0.28 or even finished craft o2 0.12;
#   details-in-progress s1 emits iteration o1 0.56, while awkward pushes look like slop o0 0.22 and early finish o2 0.22;
#   crafted work s2 emits finished craft o2 0.80, with occasional stray machine tell o0 0.04 and modest o1 0.16.
A={
  (0.60, 0.22, 0.04),
  (0.28, 0.56, 0.16),
  (0.12, 0.22, 0.80)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 accept and ship: locks default output in s0 0.78 (s1 0.14, s2 0.08); prematurely freezes a half-finished draft
#   s1 into s0 0.42/s1 0.40/s2 0.18; ships crafted s2 0.56 while starting the next default draft s0 0.32/s1 0.12.
# u1 push out of default: moves default s0 into details in progress s1 0.52 (s0 0.36, s2 0.12); repeated pushing
#   thrashes progress s1 (s0 0.34, s1 0.46, s2 0.20); over-pushing crafted s2 regresses toward s1 0.48 (s2 0.38, s0 0.14).
# u2 carve and finish details: ineffective on generic default base s0 0.66 (s1 0.24, s2 0.10); converts details
#   in progress s1 into crafted work s2 0.58 (s1 0.30, s0 0.08); over-carves crafted s2 into s1 0.62/s2 0.30/s0 0.12.
B={
  ( (0.78, 0.42, 0.32),
    (0.14, 0.40, 0.12),
    (0.08, 0.18, 0.56) ),
  ( (0.36, 0.34, 0.14),
    (0.52, 0.46, 0.48),
    (0.12, 0.20, 0.38) ),
  ( (0.66, 0.08, 0.12),
    (0.24, 0.30, 0.58),
    (0.10, 0.62, 0.30) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-2.15, 0.30, 2.55}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.62, 0.26, 0.12}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.48, 0.30, 0.22}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-2.15, 0.30, 2.55), D=(0.62, 0.26, 0.12), E=(0.48, 0.30, 0.22):
#   EU(u) = sum_o q(o | u) C[o] = -2.15 q(o0|u) + 0.3 q(o1|u) + 2.55 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: pushing the model out of its default register is needed to escape generic slop, carving details converts a pushed draft into crafted work, and accepting/shipping is right only once the work is crafted; pushing a finished piece or carving a generic base backfires, while accepting too early locks in slop.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M45.json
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

Taste-Details Craft Loop v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M45 (Robert Hackett: "We move from vibe-coding to vibe-crafting").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
