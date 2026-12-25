# GNN Model: Tiny-Network Trust Filter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Tiny-Network Trust Filter

## ModelAnnotation

A person, or a tiny-network product acting for them, chooses among expanding reach and broadcasting (u[0]), scrolling the global feed (u[1]), and sharing within a small trusted circle (u[2]), while the relationship context behind content is hidden. State s[0] is a stranger or broadcast context, s[1] is an ambiguous acquaintance context, and s[2] is a trusted-circle context of close friends who know the person's taste, history, and humor. Observations o[0] (attention-grabbing noise), o[1] (useful information), and o[2] (decisive trusted signal) are noisy because polished content can look useful without trust and a terse message from a close friend can look ordinary. Log-preference C=(-1.8, 0.30, 2.0) ranks a decisive trusted signal above useful information and both above noise, D=(0.68, 0.27, 0.05) starts mostly in stranger/acquaintance contexts after years of reach rewards, and E=(0.40, 0.35, 0.25) leans toward broadcast and feed scrolling. B is barbell-shaped rather than a smooth ladder: scrolling (u[1]) lifts stranger context s[0] into acquaintance s[1] and scatters a trusted circle back toward the middle, tiny-circle sharing (u[2]) consolidates trusted context s[2] from s[1] but often lets a trusted thread cool back toward stranger or acquaintance context when attention moves on, and broadcasting (u[0]) pulls any context toward stranger/broadcast s[0]. The designed policy scrolls while relationship context is stranger or ambiguous and switches to tiny-circle sharing once trusted context is believed; broadcasting is a deliberately dominated reach-maximizing incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of social-product adoption.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal; s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=broadcast for reach, u[1]=scroll global feed, u[2]=share within tiny circle
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], decisive trusted signal most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=stranger/broadcast, s[1]=ambiguous acquaintance, s[2]=trusted circle
E[3,type=float]        # Habit prior E[u] over u[0]=broadcast, u[1]=scroll, u[2]=tiny circle
s[3,1,type=float]      # Current belief q(s); s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal
u[1,type=int]          # Chosen action u[0]=broadcast, u[1]=scroll, u[2]=tiny circle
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

# A: P(o | s); rows are observations o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal;
# columns are hidden states s[0]=stranger/broadcast, s[1]=ambiguous acquaintance, s[2]=trusted circle. Every column sums to 1.
A={
  (0.70, 0.24, 0.08),
  (0.25, 0.60, 0.26),
  (0.05, 0.16, 0.66)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle,
# and columns are previous states; every column sums to 1.
# Action u[0] = expand reach and broadcast: pulls any context toward stranger/broadcast
#   s[0], thinning acquaintances and scattering a trusted circle; deliberately
#   dominated reach-maximizing incumbent foil in this model.
# Action u[1] = scroll the global feed: lifts stranger s[0] into acquaintance s[1],
#   holds the ambiguous middle s[1], and pulls a trusted circle s[2] back toward s[0]/s[1].
# Action u[2] = share within tiny circle: mostly noise from stranger s[0], consolidates
#   trusted circle s[2] from acquaintance s[1], and sustains s[2] only partly because
#   attention drift often cools a trusted thread back to stranger or acquaintance.
B={
  ( (0.82, 0.48, 0.54),
    (0.14, 0.42, 0.34),
    (0.04, 0.10, 0.12) ),
  ( (0.22, 0.16, 0.30),
    (0.64, 0.64, 0.54),
    (0.14, 0.20, 0.16) ),
  ( (0.78, 0.18, 0.46),
    (0.18, 0.40, 0.22),
    (0.04, 0.42, 0.32) )
}

# C: log preferences that favor decisive signals from trusted relationships: o0 < o1 < o2.
C={(-1.8, 0.30, 2.0)}

# D: start mostly in stranger and acquaintance contexts after fifteen years of reach rewards,
# with a small chance that trusted-circle relationships are already available.
D={(0.68, 0.27, 0.05)}

# E: habit prior favors broad reach and global-feed consumption.
E={(0.40, 0.35, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from current belief q(s):
#    q(s') = B[u] q(s)          for u in {broadcast u0, scroll u1, tiny circle u2}
#    q(o)  = A q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-1.80, 0.30, 2.00):
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.80 q(o0 | u) + 0.30 q(o1 | u) + 2.00 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.40, 0.35, 0.25),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.68, 0.27, 0.05), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 broad | (0.714, 0.226, 0.060) | (0.559, 0.330, 0.112) | -0.684 | 0.140 | -0.544  | 0.000
#   u1 scroll| (0.208, 0.635, 0.157) | (0.310, 0.474, 0.216) |  0.015 | 0.165 |  0.180  | 0.999
#   u2 tiny  | (0.602, 0.241, 0.157) | (0.492, 0.336, 0.172) | -0.440 | 0.212 | -0.228  | 0.001
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.657.
#
# Interpretation: scrolling the global feed is EFE-optimal over stranger/ambiguous
# beliefs (135 of 231 grid cells; at s0 EU=-0.020, IG=0.160), while tiny-circle
# sharing is EFE-optimal over trusted beliefs (96 of 231 cells; at s2 EU=-0.083,
# IG=0.271 versus scroll EU=-0.088, IG=0.190). Tiny-circle sharing is the
# IG-maximal action across most of the simplex (222 of 231 grid beliefs; scroll 9,
# broadcast 0); scroll is only slightly more informative near the pure stranger
# corner (IG 0.160 versus 0.112 at s0). Broadcasting u0 is never EFE-, EU-, or
# IG-optimal on the grid and is a deliberately dominated incumbent foil.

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

Tiny-Network Trust Filter v3 - GNN representation of a16z Big Ideas 2027 idea M41 (Joshua Lu, Speedrun: "The rise of the tiny social network").
v2 Active Inference refinement, v3 remediation: barbell trust/feed transitions, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
