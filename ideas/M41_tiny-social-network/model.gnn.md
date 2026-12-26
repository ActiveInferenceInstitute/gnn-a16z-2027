# GNN Model: Tiny-Network Trust Filter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Tiny-Network Trust Filter

## ModelAnnotation

A person, or a tiny-network social product acting for them, chooses whether to expand reach and broadcast (u[0]), scroll the global feed (u[1]), or share within a small trusted circle (u[2]) while the relationship context behind content is hidden. Hidden states follow the essay's barbell: stranger or broadcast context s[0], the sprawling ambiguous acquaintance middle s[1], and trusted-circle context s[2] of a few close friends who know taste, history, and humor; observations o[0] attention-grabbing noise, o[1] useful information, and o[2] decisive trusted signal are asymmetrically noisy. In this v5 refinement A makes as AI-polished content becomes abundant the middle more clearly noise-dominated (o0 0.62, o1 0.32, o2 0.06) while a stranger's recommendation in global context remains reliably useful information (o1 0.80, o2 0.10), and a trusted friend still emits decisive signal o2 0.80. C=(-1.9, 0.5, 2.4) ranks decisive trusted signal over useful information over noise, D=(0.13, 0.86, 0.01) concentrates on the ambiguous acquaintance middle left by fifteen years of reach rewards, and E=(0.42, 0.36, 0.22) carries broadcast and global-feed habits. B is barbell-shaped and state-contingent: broadcasting consolidates stranger/broadcast context and converts the middle into broad audience, scrolling the global feed moves acquaintances back toward stranger/broadcast context, and tiny-circle sharing is ignored from strangers, deepens shared history slowly from s[1] (s2 0.09), and sustains trust from s[2] (0.52) with attention drift. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of social-product adoption.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=attention-grabbing noise, o[1]=useful information, o[2]=decisive trusted signal; s[0]=stranger or broadcast context, s[1]=ambiguous acquaintance context, s[2]=trusted-circle context
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=expand reach and broadcast, u[1]=scroll the global feed, u[2]=share within tiny circle
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-1.9, 0.5, 2.4)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.13, 0.86, 0.01)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.42, 0.36, 0.22)
s[3,1,type=float]       # Current belief q(s): s[0]=stranger or broadcast context (global-feed creators, weak-tie audience, no relationship context); s[1]=ambiguous acquaintance context (sprawling middle; taste, intent, and shared history unclear); s[2]=trusted-circle context (few close friends who know taste, history, and humor)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=attention-grabbing noise (polished content competes for attention or feels irrelevant); o[1]=useful information (stranger/global recommendation or event listing; informative but not decisive); o[2]=decisive trusted signal (friend recommendation, invitation, or inside joke that settles plans)
u[1,type=int]           # Chosen action: u[0]=expand reach and broadcast (home posture in stranger/broadcast context; thins middle ties); u[1]=scroll the global feed (useful information in global context; pulls acquaintances back to broadcast); u[2]=share within tiny circle (deepens trusted context once shared history exists; cold and ignored from strangers)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Asymmetric confusions (v5 refinement):
#   stranger/broadcast s0 yields useful information o1 0.80 (a stranger's recommendation is information), rare decisive o2 0.10, rare noise o0 0.10;
#   acquaintance middle s1 is noise-dominated under abundant AI content: attention noise o0 0.62, useful o1 0.32, rarely decisive o2 0.06;
#   trusted circle s2 emits decisive trusted signals o2 0.80, with ordinary messages still reading as info o1 0.17 or noise o0 0.03.
A={
  (0.10, 0.62, 0.03),
  (0.80, 0.32, 0.17),
  (0.10, 0.06, 0.80)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 broadcast for reach: consolidates stranger/broadcast s0 from s0 0.68; expands middle acquaintances into a
#   broad audience from s1 -> s0 0.58 (s1 0.34, s2 0.08); betrays trusted intimacy from s2 -> s0 0.44/s1 0.42 (s2 0.14).
# u1 scroll global feed: keeps global/stranger context from s0 (s0 0.54, s1 0.38, s2 0.08); pulls ambiguous middle s1
#   back toward global/broadcast s0 0.62 (s1 0.28, s2 0.10); neglects close ties from s2 -> s1 0.56/s0 0.24 (s2 0.20).
# u2 share within tiny circle: cold and ignored from strangers s0 (stays s0 0.78, s1 0.17, s2 0.05), deepens
#   shared history only slowly from acquaintances s1 -> s0 0.37/s1 0.54/s2 0.09, and sustains trust from s2 0.52
#   with attention drift to s1 0.36/s0 0.12.
B={
  ( (0.68, 0.58, 0.44),
    (0.24, 0.34, 0.42),
    (0.08, 0.08, 0.14) ),
  ( (0.54, 0.62, 0.24),
    (0.38, 0.28, 0.56),
    (0.08, 0.10, 0.20) ),
  ( (0.78, 0.37, 0.12),
    (0.17, 0.54, 0.36),
    (0.05, 0.09, 0.52) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-1.90, 0.50, 2.40}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.13, 0.86, 0.01}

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
# Pragmatic value with C=(-1.90, 0.50, 2.40), D=(0.13, 0.86, 0.01), E=(0.42, 0.36, 0.22):
#   EU(u) = sum_o q(o | u) C[o] = -1.9 q(o0|u) + 0.5 q(o1|u) + 2.4 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: global context supplies useful information but rarely decisive trusted signals; abundant polished content makes the ambiguous acquaintance middle noise-dominated; broadcast converts the middle back into broad audience while scrolling keeps global useful information, and tiny-circle sharing only slowly deepens or sustains trust when shared history exists.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M41.json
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

Tiny-Network Trust Filter v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M41 (Joshua Lu: "The rise of the tiny social network").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
