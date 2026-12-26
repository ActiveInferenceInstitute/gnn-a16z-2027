# GNN Model: Pre-Intent Proactive Commerce

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Pre-Intent Proactive Commerce

## ModelAnnotation

A proactive shopping agent acting for a person chooses whether to wait for an explicit request (u[0]), suggest a product from device signals (u[1]), or buy proactively from an inferred need (u[2]) while the sufficiency of its context is hidden. Hidden states are under-informed context s[0], signal-rich but ambiguous need s[1] from conflicting wearables, fridges, cameras, mirrors, or wardrobe cues, and need confirmed by converging device evidence s[2]; observations o[0] mismatched/uncertain need, o[1] plausible suggestion, and o[2] well-matched proactive purchase are asymmetrically confused because sparse telemetry can fake a plausible suggestion, conflicting modalities mostly read plausible with occasional misfires, and confirmed need emits a clean matched-purchase signal with rare delivery ambiguity. C=(-2.2, 0.6, 2.6) ranks matched purchase over plausible suggestion over mismatch, D=(0.58, 0.28, 0.14) starts mostly under-informed because the essay says agents are only as good as their context, and E=(0.46, 0.32, 0.22) carries the chat-window habit of waiting. In this v5 refinement, repeated suggestions from confirmed s[2] become more clearly redundant (eroding to s1 0.48 and s0 0.26 while holding s2 only 0.26), and proactive buying from sparse s[0] or ambiguous s[1] triggers a stronger privacy/trust retreat (s0 stays s0 0.76; s1 retreats to s0 0.31 with only 0.32 reaching s2). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=mismatched or uncertain need, o[1]=plausible product suggestion, o[2]=well-matched proactive purchase; s[0]=under-informed context, s[1]=signal-rich ambiguous need, s[2]=need confirmed by converging device evidence before an explicit request
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=wait for explicit request, u[1]=suggest from device signals, u[2]=buy proactively
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-2.2, 0.6, 2.6)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.58, 0.28, 0.14)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.46, 0.32, 0.22)
s[3,1,type=float]       # Current belief q(s): s[0]=under-informed context (sparse, stale, or absent device telemetry); s[1]=signal-rich ambiguous need (conflicting sleep, skin, fridge, room, or wardrobe cues); s[2]=need confirmed by converging device evidence before an explicit request
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=mismatched or uncertain need (thin context produces an unhelpful readout); o[1]=plausible product suggestion (candidate product or reorder that may fit); o[2]=well-matched proactive purchase (purchase starts from inferred need and fits)
u[1,type=int]           # Chosen action: u[0]=wait for explicit request (safe from sparse context, but lets rich context go stale); u[1]=suggest from device signals (elicits feedback; redundant or nagging once need is confirmed); u[2]=buy proactively (executes matched purchase from confirmed need; backlash risk on thin context)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Domain-specific asymmetries:
#   s0 sparse context mostly emits o0 0.72, but stale/sparse telemetry can fake a plausible suggestion o1 0.22;
#   s1 conflicting modalities mostly read o1 0.74 with misfires o0 0.18 and rare premature confirmation o2 0.08;
#   s2 confirmed need emits a clean matched purchase o2 0.87, with delivery ambiguity o1 0.11 and rare o0 0.06.
A={
  (0.72, 0.18, 0.02),
  (0.22, 0.74, 0.11),
  (0.06, 0.08, 0.87)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 wait for request: from s0 an explicit request clarifies context into s1 0.54 (s0 0.38, s2 0.08);
#   from s1/s2 waiting lets context and the proactive timing window go stale (s1->s0 0.44; s2->s1 0.40, s2 0.42).
# u1 suggest from signals: from s0 sparse suggestion mostly stays uncertain s0 0.58 (s1 0.35, s2 0.07);
#   from s1 approval confirms need s2 0.44 (s1 0.38, s0 0.18); from s2 redundant/nagging suggestions
#   erode to s1 0.48 and s0 0.26 while holding s2 only 0.26 (v5 sharpening of suggestion fatigue).
# u2 buy proactively: from s0/s1 buying on thin or ambiguous context triggers stronger mismatch, return,
#   and privacy-trust retreat (s0->s0 0.76; s1->s0 0.31, s1 0.37, s2 0.32); from confirmed s2 it executes
#   with new-cycle drift to s1 0.36/s0 0.12 (s2 0.52).
B={
  ( (0.38, 0.44, 0.18),
    (0.54, 0.42, 0.40),
    (0.08, 0.14, 0.42) ),
  ( (0.58, 0.18, 0.26),
    (0.35, 0.38, 0.48),
    (0.07, 0.44, 0.26) ),
  ( (0.76, 0.31, 0.12),
    (0.18, 0.37, 0.36),
    (0.06, 0.32, 0.52) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-2.20, 0.60, 2.60}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.58, 0.28, 0.14}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.46, 0.32, 0.22}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-2.20, 0.60, 2.60), D=(0.58, 0.28, 0.14), E=(0.46, 0.32, 0.22):
#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0|u) + 0.6 q(o1|u) + 2.6 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: waiting clarifies sparse context but loses rich-context timing; suggestion elicits confirming feedback in ambiguity yet fatigues confirmed need; proactive buying executes from confirmed need but triggers stronger privacy/trust retreat from thin or ambiguous context.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M39.json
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

Pre-Intent Proactive Commerce v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M39 (Noah Levine: "Agents and devices unlock ‘proactive commerce’: buy before you ask").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
