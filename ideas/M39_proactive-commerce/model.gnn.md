# GNN Model: Pre-Intent Proactive Commerce

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Pre-Intent Proactive Commerce

## ModelAnnotation

A proactive shopping agent acts for a person whose need is not yet expressed, choosing whether to wait for a request, suggest a product from device signals, or buy proactively from an inferred need. State s[0] is under-informed context, s[1] is a signal-rich but ambiguous need, and s[2] is an inferred need confirmed by converging device evidence. Observations o[0] (mismatched or uncertain need), o[1] (plausible product suggestion), and o[2] (well-matched proactive purchase) are noisy because device signals can be sparse, stale, or consistent with several products. Actions u[0] wait for an explicit request, u[1] suggest from device signals, and u[2] buy proactively; C prefers o[2] over o[1] over o[0], and D starts mostly under-informed while leaving room for the agent to discover richer context. B is state-contingent: waiting keeps context sparse or lets it decay, suggesting gathers and confirms evidence, and buying pays off when the need is confirmed but is premature on thin context. The intended policy is to suggest while the need is ambiguous, buy once signals converge, and return to suggesting if a purchase misfires or context decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase; s[0]=under-informed, s[1]=signal-rich ambiguous, s[2]=need confirmed
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=wait for request, u[1]=suggest from signals, u[2]=buy proactively
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], well-matched proactive purchase most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=under-informed, s[1]=signal-rich ambiguous, s[2]=need confirmed
E[3,type=float]        # Habit prior E[u] over u[0]=wait, u[1]=suggest, u[2]=buy
s[3,1,type=float]      # Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase
u[1,type=int]          # Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively
π[3,type=float]        # Policy posterior over u[0], u[1], u[2]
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

# A: P(o | s); rows are observations o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase;
# columns are hidden states s[0]=under-informed, s[1]=signal-rich ambiguous, s[2]=need confirmed. Every column sums to 1.
A={
  (0.71, 0.14, 0.04),
  (0.24, 0.68, 0.18),
  (0.05, 0.18, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed,
# and columns are previous states; every column sums to 1.
# Action 0 = wait for explicit request, action 1 = suggest from device signals, action 2 = buy proactively.
B={
  ( (0.82, 0.55, 0.45),
    (0.14, 0.35, 0.35),
    (0.04, 0.10, 0.20) ),
  ( (0.32, 0.08, 0.04),
    (0.56, 0.60, 0.30),
    (0.12, 0.32, 0.66) ),
  ( (0.55, 0.32, 0.02),
    (0.32, 0.48, 0.08),
    (0.13, 0.20, 0.90) )
}

# C: log preferences that favor a well-matched proactive purchase: o0 < o1 < o2.
C={(-1.8, 0.25, 2.5)}

# D: start under-informed, since agents are only as good as the context they have,
# but allow that some device context may already be present.
D={(0.58, 0.29, 0.13)}

# E: habit prior favors waiting for explicit requests in a chat window.
E={(0.52, 0.30, 0.18)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# Prediction from the current belief q(s):
#   q(s') = B[u] q(s)          for u in {wait, suggest, buy proactively}
#   q(o)  = A q(s')
#
# Bayesian belief update after observing o_t following u_{t-1}:
#   q(s_t) proportional to A[o_t, :] .* (B[u_{t-1}] q(s_{t-1}))
#
# Pragmatic value, expected utility of action u:
#   EU(u) = sum_o q(o | u) C[o]
#
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u))
#
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u)
#
# Policy posterior and action selection with gamma = 16:
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u));  u_t ~ q(pi)
#
# Interpretation for this idea: suggesting from device signals is the epistemically
# useful action that turns ambiguous context into a confirmed need; C makes a
# well-matched proactive purchase the pragmatic target. Buying is pragmatic mainly
# from the confirmed state, while buying from thin context risks a mismatch.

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

Pre-Intent Proactive Commerce v2 - GNN representation of a16z Big Ideas 2027 idea M39 (Noah Levine, Frontier: "Agents and devices unlock ‘proactive commerce’: buy before you ask").
Refined for the v2 Active Inference pass with semantics-named state/observation/action comments, state-contingent transitions, model-specific equations, and an explicit active-inference reading.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
