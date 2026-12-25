# GNN Model: Pre-Intent Proactive Commerce

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Pre-Intent Proactive Commerce

## ModelAnnotation

A proactive shopping agent acting for a person chooses whether to wait for an explicit request (u[0]), suggest a product from device signals (u[1]), or buy proactively from an inferred need (u[2]), while the sufficiency of its context is hidden. State s[0] is under-informed context, s[1] is signal-rich but ambiguous need, and s[2] is an inferred need confirmed by converging device evidence. Observations o[0] (mismatched or uncertain need), o[1] (plausible product suggestion), and o[2] (well-matched proactive purchase) are noisy because device signals can be sparse, stale, or consistent with several products, and an explicit request itself is a strong context signal. Log-preference C=(-1.8, 0.25, 2.5) ranks a matched proactive purchase above a plausible suggestion and both above a mismatch, D=(0.64, 0.24, 0.12) starts mostly under-informed while allowing some context, and E=(0.42, 0.34, 0.24) mildly favors waiting and suggesting. B gives each action a genuine niche: waiting from s[0] lets an explicit request arrive and establish signal-rich context s[1] (while waiting elsewhere mostly preserves context without buying), suggesting converts ambiguous s[1] toward confirmed s[2] but can stall from sparse s[0], and buying converts confirmed s[2] into matched purchase while mismatching on thin or merely plausible context. The designed policy waits in under-informed beliefs, suggests in the ambiguous middle, and buys once context is confirmed; all three actions are EFE-optimal somewhere on the belief simplex and all three appear on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.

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
  (0.70, 0.20, 0.08),
  (0.25, 0.62, 0.18),
  (0.05, 0.18, 0.74)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need,
# and columns are previous states; every column sums to 1.
# Action u[0] = wait for explicit request: from s[0] an explicit request arrives and
#   establishes signal-rich context s[1]; from s[1]/s[2] it mostly preserves context
#   without executing a purchase.
# Action u[1] = suggest from device signals: weak from sparse s[0], but from ambiguous
#   s[1] it elicits feedback and confirms the need s[2], with some redundancy from s[2].
# Action u[2] = buy proactively: mismatches or stalls from s[0] and s[1], but from
#   confirmed s[2] it executes and sustains a well-matched proactive purchase.
B={
  ( (0.43, 0.12, 0.10),
    (0.47, 0.72, 0.35),
    (0.10, 0.16, 0.55) ),
  ( (0.65, 0.12, 0.15),
    (0.27, 0.30, 0.40),
    (0.08, 0.58, 0.45) ),
  ( (0.72, 0.38, 0.08),
    (0.20, 0.32, 0.14),
    (0.08, 0.30, 0.78) )
}

# C: log preferences that favor a well-matched proactive purchase: o0 < o1 < o2.
C={(-1.8, 0.25, 2.5)}

# D: start under-informed, since agents are only as good as the context they have,
# but allow that some device context may already be present.
D={(0.64, 0.24, 0.12)}

# E: habit prior mildly favors waiting for explicit requests in a chat window.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from current belief q(s):
#    q(s') = B[u] q(s)          for u in {wait u0, suggest u1, buy u2}
#    q(o)  = A q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-1.80, 0.25, 2.50):
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.80 q(o0 | u) + 0.25 q(o1 | u) + 2.50 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.42, 0.34, 0.24),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.64, 0.24, 0.12), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action    | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 wait   | (0.316, 0.516, 0.168) | (0.338, 0.429, 0.233) |  0.082 | 0.232 |  0.314  | 0.638
#   u1 sug.   | (0.463, 0.293, 0.244) | (0.402, 0.341, 0.257) |  0.003 | 0.286 |  0.290  | 0.348
#   u2 buy    | (0.562, 0.222, 0.217) | (0.455, 0.317, 0.228) | -0.168 | 0.276 |  0.108  | 0.013
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.417.
#
# Interpretation: all three levers are active in the 21x21 belief grid: waiting is
# EFE-optimal in the under-informed corner (53 of 231 cells; at s0 EU=-0.171, IG=0.210),
# suggesting is EFE-optimal across the ambiguous middle (105 of 231 cells; at s1
# EU=0.960, IG=0.237), and buying is EFE-optimal over confirmed beliefs (73 of 231
# cells; at s2 EU=1.314, IG=0.168). Buying has higher one-step IG than suggesting at
# pure s1 (0.296 vs 0.237) but risks mismatch and has far lower EU there; suggesting
# is IG-maximal on 69/231 grid beliefs and buying on 160/231.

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

Pre-Intent Proactive Commerce v3 - GNN representation of a16z Big Ideas 2027 idea M39 (Noah Levine, Frontier: "Agents and devices unlock 'proactive commerce': buy before you ask").
v2 Active Inference refinement, v3 remediation: three genuinely competitive levers, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
