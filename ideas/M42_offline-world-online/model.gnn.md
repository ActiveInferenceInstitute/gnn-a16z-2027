# GNN Model: Conversational Offline Marketplace

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Conversational Offline Marketplace

## ModelAnnotation

An AI procurement agent acting for a customer chooses whether to require formal vendor onboarding (u[0]), contact vendors on their existing email/SMS/phone channels (u[1]), or coordinate a purchase (u[2]), while transaction progress with the offline vendor is hidden. State s[0] is offline unlisted supply whose prices and availability live in conversations, s[1] is a conversational quote in progress across channels, and s[2] is a coordinated offline purchase using the tools the vendor already has. Observations o[0] (unlisted or stalled response), o[1] (quote and availability gathered), and o[2] (purchase completed with an offline vendor) are noisy because a slow vendor can look unwilling, a promising quote can still stall, and a completed purchase can look delayed during follow-up. Log-preference C=(-1.9, 0.45, 2.2) ranks a completed purchase above a gathered quote and both above a stall, D=(0.78, 0.16, 0.06) starts mostly unlisted because much of the economy never onboarded, and E=(0.44, 0.34, 0.22) reflects a habit of requiring formal onboarding. B is state-contingent: requiring onboarding (u[0]) keeps unlisted vendors stalled and degrades active conversations; contacting existing channels (u[1]) pulls unlisted supply into conversational quoting s[1], clarifies quotes, and reopens follow-up after a completed purchase; coordinating (u[2]) stalls from unlisted s[0], converts a quote s[1] into a completed purchase s[2] with follow-up risk, and sustains completion amid new-request resets from s[2]. The designed policy contacts vendors while supply is unlisted or a quote is incomplete, coordinates once a quote is credible, and returns to contacting after a stall or new request; u[0] is a deliberately dominated onboarding-incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of offline-commerce adoption.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed; s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=require onboarding, u[1]=contact existing channels, u[2]=coordinate purchase
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], completed offline purchase most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase
E[3,type=float]        # Habit prior E[u] over u[0]=onboarding, u[1]=contact, u[2]=coordinate
s[3,1,type=float]      # Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed
u[1,type=int]          # Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate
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

# A: P(o | s); rows are observations o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed;
# columns are hidden states s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase. Every column sums to 1.
A={
  (0.74, 0.28, 0.18),
  (0.21, 0.58, 0.24),
  (0.05, 0.14, 0.58)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase,
# and columns are previous states; every column sums to 1.
# Action u[0] = require formal onboarding: keeps unlisted s[0] stalled, pushes active
#   conversations back toward s[0], and degrades a coordinated purchase toward
#   unlisted/quote states; deliberately dominated onboarding-incumbent foil here.
# Action u[1] = contact on existing channels: turns unlisted s[0] into conversational
#   quoting s[1], clarifies and extends s[1], and reopens conversations with a new
#   request or follow-up from s[2] while retaining some completed-state mass.
# Action u[2] = coordinate purchase: stalls from unlisted s[0], converts a gathered
#   quote s[1] into completed s[2] with follow-up risk, and sustains s[2] while
#   cycling part of the pipeline back to unlisted/quote states for a new request.
B={
  ( (0.86, 0.42, 0.34),
    (0.10, 0.42, 0.48),
    (0.04, 0.16, 0.18) ),
  ( (0.32, 0.18, 0.26),
    (0.60, 0.54, 0.54),
    (0.08, 0.28, 0.20) ),
  ( (0.70, 0.14, 0.38),
    (0.24, 0.32, 0.24),
    (0.06, 0.54, 0.38) )
}

# C: log preferences that favor a completed offline purchase: o0 < o1 < o2.
C={(-1.9, 0.45, 2.2)}

# D: start in the offline unlisted state, since much of the economy never onboarded,
# with some chance that a vendor conversation is already in progress.
D={(0.78, 0.16, 0.06)}

# E: habit prior favors requiring formal onboarding as past marketplaces did.
E={(0.44, 0.34, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from current belief q(s):
#    q(s') = B[u] q(s)          for u in {onboarding u0, contact u1, coordinate u2}
#    q(o)  = A q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-1.90, 0.45, 2.20):
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.90 q(o0 | u) + 0.45 q(o1 | u) + 2.20 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.44, 0.34, 0.22),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.78, 0.16, 0.06), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action    | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 onb.   | (0.758, 0.174, 0.068) | (0.622, 0.276, 0.101) | -0.834 | 0.121 | -0.713  | 0.000
#   u1 contact| (0.294, 0.587, 0.119) | (0.403, 0.431, 0.166) | -0.207 | 0.150 | -0.057  | 0.995
#   u2 coord. | (0.591, 0.253, 0.156) | (0.536, 0.308, 0.155) | -0.538 | 0.182 | -0.357  | 0.005
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.869.
#
# Interpretation: contacting vendors on existing channels is EFE-optimal over
# unlisted/missing-quote beliefs (105 of 231 grid cells; at s0 EU=-0.279, IG=0.138),
# while coordinating the purchase is EFE-optimal over gathered-quote and completed
# beliefs (126 of 231 cells; at s1 EU=0.406, IG=0.171 and at s2 EU=-0.052, IG=0.221).
# Coordinating is the IG-maximal action across most of the simplex (225 of 231 grid
# beliefs; contacting 2, onboarding 4); contacting is only slightly more informative
# at the pure unlisted corner (IG 0.138 versus 0.129 at s0). Requiring onboarding
# u0 is never EFE- or EU-optimal on the grid and is a deliberately dominated foil.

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

Conversational Offline Marketplace v3 - GNN representation of a16z Big Ideas 2027 idea M42 (Kenan Saleh, Speedrun: "AI will bring the rest of the offline world online").
v2 Active Inference refinement, v3 remediation: distinct conversational follow-up/reset transitions, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
