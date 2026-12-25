# GNN Model: Experience-Seeking Consumer Choice

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Experience-Seeking Consumer Choice

## ModelAnnotation

An attention-allocating consumer chooses between efficient utility work (u[0]), a solo AI experience (u[1]), and inviting friends to co-create a shared AI experience (u[2]), while the depth of the current experience is hidden. Hidden state s[0] is a shallow single-player or utilitarian session, s[1] is a responsive solo experience that adapts to choices and remembers prior interactions, and s[2] is a shared immersive experience in which friends co-create and persist. Observations o[0] (flat or utilitarian outcome), o[1] (engaging adaptive experience), and o[2] (shared story worth remembering) are noisy readouts because a responsive solo session can still look flat and a shared session can return an ambiguous signal. Log-preference C=(-1.8, 0.35, 2.2) values shared stories most and flat utility least, prior D=(0.76, 0.18, 0.06) starts shallow while allowing some responsiveness or social depth, and habit E=(0.40, 0.35, 0.25) leans toward utility and solo use. B is state-contingent: solo engagement (u[1]) moves a shallow session toward responsive solo play and slips a shared session back toward solo, inviting friends (u[2]) converts a responsive solo session into a shared one and sustains it with lapses back to shallow or solo, and efficient utility (u[0]) keeps or drags the session shallow. The designed policy probes with solo engagement while s[0] is plausible, shifts to inviting friends once responsive or shared depth is believed, and returns to solo after a flat signal or social lapse; u[0] is a deliberately dominated incumbent outcomemaxxing foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of consumer entertainment demand.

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
  (0.74, 0.22, 0.18),
  (0.21, 0.60, 0.24),
  (0.05, 0.18, 0.58)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive,
# and columns are previous states; every column sums to 1.
# Action u[0] = use efficient utility: keeps a shallow session shallow and pulls
#   responsive or shared sessions back toward shallow/utilitarian use; this is a
#   deliberately dominated incumbent/outcomemaxxing foil in this illustrative model.
# Action u[1] = engage solo AI experience: lifts shallow s[0] into responsive solo
#   s[1], consolidates responsive s[1], and can pull a shared s[2] session back to
#   solo s[1] when the consumer disengages from the group.
# Action u[2] = invite friends to co-create: premature from shallow s[0] (mostly
#   leaves the session shallow or only partially responsive, rarely shared), converts
#   a responsive solo s[1] session into shared s[2], and sustains s[2] with occasional
#   lapses back to shallow s[0] or solo s[1].
B={
  ( (0.84, 0.40, 0.30),
    (0.12, 0.46, 0.52),
    (0.04, 0.14, 0.18) ),
  ( (0.36, 0.16, 0.16),
    (0.56, 0.68, 0.70),
    (0.08, 0.16, 0.14) ),
  ( (0.56, 0.14, 0.32),
    (0.38, 0.30, 0.24),
    (0.06, 0.56, 0.44) )
}

# C: log preferences that favor shared story-worthy experiences: o0 < o1 < o2.
C={(-1.8, 0.35, 2.2)}

# D: most mass starts in the shallow single-player state, with meaningful uncertainty
# about whether a responsive or shared experience is already reachable.
D={(0.76, 0.18, 0.06)}

# E: habit prior still leans toward efficient utility use after the outcomemaxxing phase.
E={(0.40, 0.35, 0.25)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction from the current belief q(s):
#    q(s') = B[u] q(s)          for u in {utility u0, solo u1, invite u2}
#    q(o)  = A q(s') = sum_s' A[o, s'] q(s')
#
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).
#
# 3. Pragmatic value with C = (-1.80, 0.35, 2.20):
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.80 q(o0 | u) + 0.35 q(o1 | u) + 2.20 q(o2 | u).
#
# 4. Epistemic value, expected state information gain:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
#
# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:
#    neg-EFE(u) = EU(u) + IG(u),
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.40, 0.35, 0.25),  u_t ~ q(pi).
#
# Worked one-step calculation at the initial prior D = (0.76, 0.18, 0.06), gamma = 16
# (deterministic from the committed matrices, before the first observation):
#   action  | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)
#   u0 util | (0.728, 0.205, 0.066) | (0.596, 0.292, 0.112) | -0.725 | 0.144 | -0.581  | 0.000
#   u1 solo | (0.312, 0.590, 0.098) | (0.378, 0.443, 0.179) | -0.133 | 0.163 |  0.030  | 0.893
#   u2 inv. | (0.470, 0.357, 0.173) | (0.457, 0.354, 0.188) | -0.286 | 0.205 | -0.081  | 0.107
# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.773.
#
# Interpretation: pragmatic C makes a shared story (o2) the target, so solo engagement
# is the EFE-optimal entry move near shallow beliefs (59 of 231 grid beliefs) while
# inviting friends is EFE-optimal over responsive/shared beliefs (172 of 231 grid
# beliefs; utility u0 is 0/231). Inviting friends is also the IG-maximal action across
# most of the belief simplex (212 of 231 grid beliefs; IG 0.168 versus 0.166 for solo
# and 0.098 for utility at pure s0, and 0.219 versus 0.130 at s2); solo engagement is
# never an IG-grid maximizer and is chosen from shallow beliefs for its pragmatic entry
# value. Utility u0 is never EFE-optimal and is a deliberately dominated incumbent foil.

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

Experience-Seeking Consumer Choice v3 - GNN representation of a16z Big Ideas 2027 idea M37 (Alex Immerman, Growth: "Experiencemaxxing").
v2 Active Inference refinement, v3 remediation: distinct state-contingent transitions, exact C substitution and worked t=0 EFE table, narrative aligned to computed IG/EFE regions, robust across seeds 0-4.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
