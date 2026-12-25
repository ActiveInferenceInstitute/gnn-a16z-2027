# GNN Model: Imagine-to-Make Custom Product

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Imagine-to-Make Custom Product

## ModelAnnotation

A shopper-creator decides whether to pick an in-stock mass-produced item (u[0]), visualize and customize a design with AI (u[1]), or order a custom make (u[2]), while the true state of the imagined product is hidden. State s[0] is a vague or generic product, s[1] is a refined custom design close to a buildable specification, and s[2] is a realized one-of-a-kind product that has been made and shipped. Observations o[0] (generic or stalled outcome), o[1] (fitting design preview), and o[2] (custom product delivered) are noisy because a preview can look right before production is feasible, an order can stall or misroute, and a delivered product can briefly look delayed. Log-preference C=(-2.3, 0.40, 2.4) rewards delivery most and generic outcomes least, D=(0.70, 0.21, 0.09) starts mostly vague while keeping some design progress uncertain, and E=(0.46, 0.33, 0.21) reflects a habit of buying in stock. B is state-contingent: customization (u[1]) turns a vague idea into a refined design, iterates on a refined design, and starts a fresh iteration after delivery; ordering (u[2]) converts a refined design into a realized product with remake resets, sustains delivery while returning part of the pipeline to vague/refined states for the next item, and mostly stalls from vague s[0]; picking in stock (u[0]) keeps the product generic. The designed policy customizes while design readiness is vague, orders once a refined preview is credible, and returns to customization after a stall or when a new iteration begins; u[0] is a deliberately dominated incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of custom manufacturing adoption.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered; s[0]=vague, s[1]=refined design, s[2]=realized product
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=pick in-stock, u[1]=visualize/customize, u[2]=order custom make
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], delivered custom product most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=vague/generic, s[1]=refined design, s[2]=realized product
E[3,type=float]        # Habit prior E[u] over u[0]=in-stock, u[1]=customize, u[2]=order custom
s[3,1,type=float]      # Current belief q(s); s[0]=vague, s[1]=refined design, s[2]=realized product
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered
u[1,type=int]          # Chosen action u[0]=in-stock, u[1]=customize, u[2]=order custom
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

# A: P(o | s); rows are observations o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered;
# columns are hidden states s[0]=vague/generic, s[1]=refined design, s[2]=realized product. Every column sums to 1.
A={
  (0.72, 0.24, 0.14),
  (0.24, 0.66, 0.20),
  (0.04, 0.10, 0.66)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=vague, s[1]=refined design, s[2]=realized product,
# and columns are previous states; every column sums to 1.
# Action u[0] = pick in-stock mass-produced item: holds vague s[0] or pulls a refined
#   or realized custom product back to generic/refined bulk supply; deliberately
#   dominated incumbent foil in this model.
# Action u[1] = visualize and customize with AI: moves vague s[0] to refined s[1],
#   iterates on s[1], and begins a new refinement iteration from realized s[2].
# Action u[2] = order custom make: mostly stalls from vague s[0], converts refined s[1]
#   to realized s[2] with remake/backtrack risk, and sustains s[2] while cycling part
#   of the pipeline back to vague or refined states for the next custom item.
B={
  ( (0.84, 0.36, 0.70),
    (0.12, 0.50, 0.22),
    (0.04, 0.14, 0.08) ),
  ( (0.38, 0.10, 0.26),
    (0.56, 0.84, 0.58),
    (0.06, 0.06, 0.16) ),
  ( (0.66, 0.20, 0.52),
    (0.28, 0.25, 0.06),
    (0.06, 0.55, 0.42) )
}

# C: log preferences that favor a delivered one-of-a-kind product: o0 < o1 < o2.
C={(-2.3, 0.40, 2.4)}

# D: most mass starts in the vague or generic state, since most goods are still bulk
# in-stock items, but some designs may already be closer to buildable than they look.
D={(0.70, 0.21, 0.09)}

# E: habit prior leans toward picking an existing in-stock mass-produced item.
E={(0.46, 0.33, 0.21)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from current belief q(s):
#    q(s') = B[u] q(s)          for u in {in-stock u0, customize u1, order u2}
#    q(o)  = A q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-2.30, 0.40, 2.40):
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.30 q(o0 | u) + 0.40 q(o1 | u) + 2.40 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.46, 0.33, 0.21),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.70, 0.21, 0.09), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 stock | (0.727, 0.209, 0.065) | (0.582, 0.325, 0.093) | -0.987 | 0.153 | -0.834  | 0.000
#   u1 cust. | (0.310, 0.621, 0.069) | (0.382, 0.498, 0.120) | -0.392 | 0.164 | -0.228  | 0.850
#   u2 order | (0.551, 0.254, 0.195) | (0.485, 0.339, 0.176) | -0.556 | 0.249 | -0.308  | 0.150
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.914.
#
# Interpretation: customization is the EFE-optimal entry action over vague design
# beliefs (63 of 231 grid beliefs; IG=0.167 versus 0.162 for ordering at pure s0),
# while ordering is EFE-optimal over refined/realized beliefs (168 of 231 grid beliefs)
# and is the IG-maximal action across almost the whole simplex (230 of 231 grid
# beliefs; IG=0.256 at s1 and 0.283 at s2). Because another order or variant can
# re-enter the design pipeline, ordering and customizing sit within 0.066 neg-EFE at
# one-hot s2 (policy 0.647 versus 0.353), making the post-delivery policy soft rather
# than locked. In-stock u0 is never EFE-optimal and is a deliberately dominated foil.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10
gamma: 16.0

## Footer

Imagine-to-Make Custom Product v3 - GNN representation of a16z Big Ideas 2027 idea M38 (Josh Elman, Consumer: "From your imagination to real products almost instantly with AI").
v2 Active Inference refinement, v3 remediation: distinct remake-loop transitions, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
