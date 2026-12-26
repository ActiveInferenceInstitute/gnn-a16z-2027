# GNN Model: Conversational Offline Marketplace

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Conversational Offline Marketplace

## ModelAnnotation

An AI procurement agent acting for a customer chooses whether to require formal vendor onboarding (u[0]), contact vendors on their existing email/SMS/phone channels (u[1]), or coordinate the purchase (u[2]) while transaction progress with an offline vendor is hidden. Hidden states are offline unlisted supply s[0] whose prices and availability live only in conversations, a conversational quote in progress s[1] across messy threads, and a coordinated offline purchase s[2] made with tools the vendor already uses; observations o[0] unlisted/stalled response, o[1] quote gathered, and o[2] purchase completed are asymmetrically noisy because an auto-reply or old website price can impersonate a quote, a slow vendor can look like a stall, and a tentative yes can read as completion before confirmation. C=(-2.0, 0.55, 2.3) ranks completed purchase over gathered quote over stall, D=(0.74, 0.20, 0.06) starts mostly unlisted because much of the economy never onboarded, and E=(0.44, 0.34, 0.22) reflects the habit of requiring formal onboarding from earlier marketplaces. In this v5 refinement B strengthens the universal-channel conduit (contacting existing channels moves unlisted s0 to quote s1 0.60 and closes quotes s1 into completed s2 0.44) while making completion cycle more realistically back into follow-up/new requests (s2 -> s1 0.46, s0 0.18, s2 0.36). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of offline-commerce adoption.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=unlisted or stalled response, o[1]=quote and availability gathered, o[2]=purchase completed with offline vendor; s[0]=offline unlisted supply, s[1]=conversational quote in progress, s[2]=coordinated offline purchase
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=require formal onboarding, u[1]=contact on existing channels, u[2]=coordinate purchase
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-2.0, 0.55, 2.3)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.74, 0.2, 0.06)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.44, 0.34, 0.22)
s[3,1,type=float]       # Current belief q(s): s[0]=offline unlisted supply (prices and availability trapped in conversations, no quote); s[1]=conversational quote in progress (email/SMS/phone threads clarifying details and comparing quotes); s[2]=coordinated offline purchase (vendor confirmed using tools it already has; follow-up risk)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=unlisted or stalled response (silence, vague reply, dead thread, or no quote); o[1]=quote and availability gathered (vendor responds over existing channel with price and timing); o[2]=purchase completed with offline vendor (booking/purchase confirmed without new software)
u[1,type=int]           # Chosen action: u[0]=require formal onboarding (platform barrier; stalls unlisted vendors and kills live conversations); u[1]=contact on existing channels (email/SMS/phone quoting, clarification, follow-up; reopens completed threads); u[2]=coordinate purchase (closes a gathered quote; stalls from unlisted supply and resets after new requests)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Conversational-channel asymmetries:
#   unlisted s0 usually stalls (o0 0.80), but an auto-reply or stale website price can impersonate a quote o1 0.16;
#   quote-in-progress s1 emits quotes o1 0.62, while slow/busy vendors read as stall o0 0.30 and tentative yes as done o2 0.08;
#   coordinated s2 emits a clean completed o2 0.72, while reschedule/follow-up calls read as quote o1 0.26 or rare stall o0 0.02.
A={
  (0.80, 0.30, 0.02),
  (0.16, 0.62, 0.26),
  (0.04, 0.08, 0.72)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 require formal onboarding: stalls unlisted s0 0.84; pushes active quote s1 back to s0 0.48 (s1 0.42, s2 0.10);
#   migration friction degrades coordinated s2 to s1 0.48/s0 0.16 (s2 0.36).
# u1 contact existing channels: converts unlisted s0 to conversational quoting s1 0.60 (s0 0.32, s2 0.08); clarifies
#   and closes quotes from s1 (s1 0.44, s2 0.44, s0 0.12); reopens completed s2 for new requests/follow-up
#   (s1 0.46, s2 0.40, s0 0.14).
# u2 coordinate purchase: premature from unlisted s0 0.72 (s0 0.72, s1 0.22, s2 0.06); converts gathered quote s1
#   to completed s2 0.52 with follow-up risk (s1 0.34, s0 0.14); resets/sustains completed s2 as s2 0.36,
#   s1 0.46, s0 0.18 for new customer requests and follow-up.
B={
  ( (0.84, 0.48, 0.16),
    (0.12, 0.42, 0.48),
    (0.04, 0.10, 0.36) ),
  ( (0.32, 0.12, 0.14),
    (0.60, 0.44, 0.46),
    (0.08, 0.44, 0.40) ),
  ( (0.72, 0.14, 0.18),
    (0.22, 0.34, 0.46),
    (0.06, 0.52, 0.36) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-2.00, 0.55, 2.30}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.74, 0.20, 0.06}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.44, 0.34, 0.22}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-2.00, 0.55, 2.30), D=(0.74, 0.20, 0.06), E=(0.44, 0.34, 0.22):
#   EU(u) = sum_o q(o | u) C[o] = -2.0 q(o0|u) + 0.55 q(o1|u) + 2.3 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: formal onboarding is a barrier misaligned with unlisted offline vendors; contacting vendors on channels they already use turns unlisted supply into quotes, clarifies and closes quotes, and reopens completed threads; coordinating closes a gathered quote but stalls on unlisted supply and cycles into follow-up or new-request resets.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M42.json
# and the manuscript table; they are not hand-copied into this model file.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=14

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
num_timesteps: 14
gamma: 16.0

## Footer

Conversational Offline Marketplace v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M42 (Kenan Saleh: "AI will bring the rest of the offline world online").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
