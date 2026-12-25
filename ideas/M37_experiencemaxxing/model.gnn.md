# GNN Model: Experience-Seeking Consumer Choice

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Experience-Seeking Consumer Choice

## ModelAnnotation

A consumer allocates one block of attention among efficient utility work, a solo AI experience, and a shared AI experience, and must infer how deep the experience actually is from noisy engagement signals. Hidden state s[0] is a shallow single-player or utilitarian session, s[1] is a responsive solo experience that adapts to choices and remembers prior interactions, and s[2] is a shared immersive experience in which friends co-create and persist. Observations o[0] (flat or utilitarian outcome), o[1] (engaging adaptive experience), and o[2] (shared story worth remembering) are noisy readouts: a responsive solo session can still look flat, and a shared session can produce an ambiguous signal. Actions u[0] use efficient utility, u[1] engage a solo AI experience, and u[2] invite friends to co-create; C prefers o[2] over o[1] over o[0], and D starts mostly shallow while leaving real uncertainty. B is state-contingent: utility use keeps the session shallow, solo engagement is the informative route from shallow toward responsive, and inviting friends consolidates a shared experience only once responsiveness exists. The intended policy therefore probes with solo engagement while depth is uncertain, commits socially once the session looks responsive, and falls back to solo engagement if a shared session decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a fitted model of consumer entertainment demand.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story; s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=use efficient utility, u[1]=engage solo AI experience, u[2]=invite friends to co-create
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], shared story most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive
E[3,type=float]        # Habit prior E[u] over u[0]=utility, u[1]=solo, u[2]=invite friends
s[3,1,type=float]      # Current belief q(s); s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story
u[1,type=int]          # Chosen action u[0]=use utility, u[1]=engage solo, u[2]=invite friends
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

# A: P(o | s); rows are observations o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story;
# columns are hidden states s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive. Every column sums to 1.
A={
  (0.70, 0.16, 0.05),
  (0.24, 0.64, 0.20),
  (0.06, 0.20, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive,
# and columns are previous states; every column sums to 1.
# Action 0 = use efficient utility, action 1 = engage solo AI experience, action 2 = invite friends to co-create.
B={
  ( (0.80, 0.55, 0.45),
    (0.15, 0.35, 0.35),
    (0.05, 0.10, 0.20) ),
  ( (0.38, 0.08, 0.04),
    (0.52, 0.62, 0.30),
    (0.10, 0.30, 0.66) ),
  ( (0.55, 0.32, 0.03),
    (0.32, 0.48, 0.10),
    (0.13, 0.20, 0.87) )
}

# C: log preferences that favor shared story-worthy experiences: o0 < o1 < o2.
C={(-2.0, 0.35, 2.3)}

# D: most mass starts in the shallow single-player state, with meaningful uncertainty
# about whether a responsive or shared experience is already reachable.
D={(0.78, 0.16, 0.06)}

# E: habit prior still leans toward efficient utility use after the outcomemaxxing phase.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# Prediction from the current belief q(s):
#   q(s') = B[u] q(s)                            for u in {utility, solo, invite}
#   q(o)  = A q(s')
#
# Bayesian belief update after observing o_t following action u_{t-1}:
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
# Interpretation for this idea: C makes shared story-worthy observations pragmatically
# valuable, while solo engagement is the epistemically valuable action that reveals
# whether the experience can become responsive. Inviting friends is pragmatic chiefly
# from the responsive state, where it can consolidate a shared experience.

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

Experience-Seeking Consumer Choice v2 - GNN representation of a16z Big Ideas 2027 idea M37 (Alex Immerman, Growth: "Experiencemaxxing").
Refined for the v2 Active Inference pass with semantics-named state/observation/action comments, state-contingent transitions, model-specific equations, and an explicit active-inference reading.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
