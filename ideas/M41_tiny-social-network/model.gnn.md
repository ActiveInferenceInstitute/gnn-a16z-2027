# GNN Model: Tiny-Network Trust Filter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Tiny-Network Trust Filter

## ModelAnnotation

A person, or a tiny-network product acting for them, decides whether to broadcast for reach, scroll the global feed, or share within a small trusted circle, while the relationship context behind content is hidden. State s[0] is a stranger or broadcast context, s[1] is an ambiguous acquaintance context, and s[2] is a trusted-circle context of close friends who know the person's taste, history, and humor. Observations o[0] (attention-grabbing noise), o[1] (useful information), and o[2] (decisive trusted signal) are noisy because polished content can look useful without trust, and a terse message from a close friend can be decisive despite looking ordinary. Actions u[0] expand reach and broadcast, u[1] scroll the global feed, and u[2] share within the tiny circle; C prefers o[2] over o[1] over o[0], and D starts mostly in stranger and acquaintance contexts after years of reach rewards. B is state-contingent: broadcasting keeps context broad and thin, scrolling is the exploratory action that can surface acquaintance signals and deepen trust, and tiny-circle sharing consolidates a trusted context once it exists. The intended policy is to explore the broader feed while trust is uncertain, shift to the tiny circle when signals become decisive, and return to exploration when a trusted thread goes quiet. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of social-product adoption.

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
  (0.72, 0.17, 0.05),
  (0.23, 0.66, 0.17),
  (0.05, 0.17, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle,
# and columns are previous states; every column sums to 1.
# Action 0 = expand reach and broadcast, action 1 = scroll the global feed, action 2 = share within tiny circle.
B={
  ( (0.78, 0.55, 0.45),
    (0.17, 0.35, 0.35),
    (0.05, 0.10, 0.20) ),
  ( (0.30, 0.10, 0.05),
    (0.55, 0.58, 0.30),
    (0.15, 0.32, 0.65) ),
  ( (0.55, 0.35, 0.03),
    (0.32, 0.45, 0.12),
    (0.13, 0.20, 0.85) )
}

# C: log preferences that favor decisive signals from trusted relationships: o0 < o1 < o2.
C={(-2.5, 0.25, 2.4)}

# D: start mostly in stranger and acquaintance contexts after fifteen years of reach rewards,
# with some chance that trusted-circle relationships are already available.
D={(0.52, 0.32, 0.16)}

# E: habit prior favors broad reach and global-feed consumption.
E={(0.46, 0.34, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# Prediction from the current belief q(s):
#   q(s') = B[u] q(s)          for u in {broadcast, scroll feed, tiny circle}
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
# Interpretation for this idea: scrolling is the epistemically useful action that
# reveals whether a sender or thread carries acquaintance or trusted context, while
# C makes a decisive trusted signal the pragmatic target. Tiny-circle sharing is
# pragmatic mainly once trust exists; broadcasting preserves thin stranger context.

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

Tiny-Network Trust Filter v2 - GNN representation of a16z Big Ideas 2027 idea M41 (Joshua Lu, Speedrun: "The rise of the tiny social network").
Refined for the v2 Active Inference pass with semantics-named state/observation/action comments, state-contingent transitions, model-specific equations, and an explicit active-inference reading.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
