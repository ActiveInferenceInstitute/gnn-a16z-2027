# GNN Model: Agentic Marketplace Mechanism

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Agentic Marketplace Mechanism

## ModelAnnotation

A two-sided marketplace platform designer chooses whether to treat agents like human users (u[0]), block or restrict agents (u[1]), or design an agent-native mechanism (u[2]), while the true quality of the market's agent channel is hidden. State s[0] is a legacy or blocked agent channel with thin interfaces, s[1] is a rich interface without shared offer visibility, and s[2] is an agent-native mechanism in which buyer and seller agents negotiate with rich context and shared offers. Observations o[0] (strained agent interaction), o[1] (partial agent fit), and o[2] (well-run agent market) are noisy because friction can look like agent misbehavior, a richer interface can still lack the shared offer board, and an experimental mechanism can churn into strained or partial states. Log-preference C=(-2.0, 0.35, 2.2) ranks a well-run agent market above partial fit and both above strain, D=(0.72, 0.19, 0.09) starts mostly legacy while allowing some interface work, and E=(0.42, 0.30, 0.28) leans toward human-style treatment and blocking. B is state-contingent: treating agents as humans opens a partial interface from legacy s[0] and consolidates s[1] but erodes a native mechanism s[2], designing native mostly stalls from legacy s[0], adds shared offer visibility from partial fit s[1] toward s[2], and sustains s[2] through experimental churn that returns part of the market to legacy/partial states, while blocking (u[1]) preserves or pushes the platform back to legacy s[0]. The designed policy uses human-style treatment to escape legacy and build partial fit, then shifts to agent-native mechanism design once partial fit is believed; blocking remains a deliberately dominated incumbent containment foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of agentic marketplace design.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=strained interaction, o[1]=partial fit, o[2]=well-run market; s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native mechanism
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=treat agents as humans, u[1]=block/restrict agents, u[2]=design agent-native mechanism
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], well-run agent market most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native mechanism
E[3,type=float]        # Habit prior E[u] over u[0]=human-style, u[1]=block, u[2]=native design
s[3,1,type=float]      # Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market
u[1,type=int]          # Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native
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

# A: P(o | s); rows are observations o[0]=strained interaction, o[1]=partial fit, o[2]=well-run market;
# columns are hidden states s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native mechanism. Every column sums to 1.
A={
  (0.68, 0.22, 0.13),
  (0.27, 0.58, 0.24),
  (0.05, 0.20, 0.63)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native,
# and columns are previous states; every column sums to 1.
# Action u[0] = treat agents as humans: opens a partial human-style interface from
#   legacy s[0] toward s[1], consolidates partial fit s[1], and erodes a native
#   mechanism s[2] back toward partial/legacy flows.
# Action u[1] = block or restrict agents: preserves legacy/blocked s[0] and pushes
#   richer channels back toward strain; a deliberately dominated incumbent
#   containment foil in this illustrative model.
# Action u[2] = design agent-native mechanism: from legacy s[0] it mostly stalls in
#   strain with some partial fit, from partial fit s[1] it adds shared offer
#   visibility toward s[2], and from s[2] it sustains the native mechanism amid
#   experimental churn back to legacy and partial-fit states.
B={
  ( (0.30, 0.14, 0.50),
    (0.60, 0.72, 0.38),
    (0.10, 0.14, 0.12) ),
  ( (0.86, 0.62, 0.56),
    (0.10, 0.30, 0.34),
    (0.04, 0.08, 0.10) ),
  ( (0.68, 0.16, 0.54),
    (0.28, 0.30, 0.20),
    (0.04, 0.54, 0.26) )
}

# C: log preferences that favor a well-run agent market: o0 < o1 < o2.
C={(-2.0, 0.35, 2.2)}

# D: start in the legacy or blocked state, as platforms mostly treat agents like humans
# or block them, with some chance that richer agent interfaces already exist.
D={(0.72, 0.19, 0.09)}

# E: habit prior splits between human-like treatment and blocking agents.
E={(0.42, 0.30, 0.28)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from current belief q(s):
#    q(s') = B[u] q(s)          for u in {humans u0, block u1, native u2}
#    q(o)  = A q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-2.00, 0.35, 2.20):
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.00 q(o0 | u) + 0.35 q(o1 | u) + 2.20 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.42, 0.30, 0.28),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.72, 0.19, 0.09), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 human | (0.288, 0.603, 0.109) | (0.342, 0.454, 0.204) | -0.078 | 0.146 |  0.068  | 0.994
#   u1 block | (0.787, 0.160, 0.053) | (0.577, 0.318, 0.105) | -0.813 | 0.112 | -0.701  | 0.000
#   u2 nativ | (0.569, 0.277, 0.155) | (0.468, 0.351, 0.181) | -0.414 | 0.190 | -0.224  | 0.006
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.684.
#
# Interpretation: treating agents as humans is the diagnostic opening move from
# legacy beliefs (EFE-optimal in 97 of 231 grid cells; at s0 EU=-0.104, IG=0.145),
# while designing agent-native mechanisms is EFE-optimal across partial/native
# beliefs (134 of 231 cells; at s1 EU=0.529, IG=0.178) and is the IG-maximal action
# in 225 of 231 cells (one-hot IG 0.223 at s2 versus 0.176 for human-style treatment
# and 0.167 for blocking; 0.178 at s1 versus 0.114 and 0.154). Blocking u1 is never
# EFE-, EU-, or IG-optimal anywhere on the grid and is a deliberately dominated
# containment foil.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=15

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
num_timesteps: 15
gamma: 16.0

## Footer

Agentic Marketplace Mechanism v3 - GNN representation of a16z Big Ideas 2027 idea M40 (Pranav Garimidi, Frontier: "Mechanism design by agents becomes real").
v2 Active Inference refinement, v3 remediation: source-faithful platform-designer posture semantics, distinct churn transitions, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
