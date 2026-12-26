# GNN Model: Physical Design Verification Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Physical Design Verification Loop

## ModelAnnotation

A physical-design engineer or AI design agent chooses the next verification step: run the fast AI edit-and-check CAD loop (u0), run simulation and world models (u1), or build, measure, and test a physical prototype (u2). Hidden states are s0 an unverified design, s1 a digitally verified design, and s2 a physically validated prototype. Observations are noisy verification readouts: o0 verification failures, o1 digital checks pass, and o2 physical test confirms, where rule gaps let an unverified design pass digital checks and physical non-determinism makes digitally verified designs fail or pass noisily. Preferences C = (-1.25, 0.05, 1.55) rank o2 above o1 above o0, so survival in physical test is valued well above merely passing rules because real tests grow slower, costlier, and more expert-dependent closer to product. Prior D = (0.56, 0.31, 0.13) starts mostly unverified with meaningful digital progress, and habit E = (0.44, 0.30, 0.26) reflects an AI-coding-style bias toward cheap edit-check loops. Transitions are a rotated loop rather than a simple ladder: CAD edit-check is the early rule-fixing lever and causes churn at the validated frontier, build-measure-test converts digital verification to physical validation but risks regression from non-determinism, and calibrated simulation preserves the validated frontier. This is an illustrative 3x3x3 categorical POMDP, not an empirical design-productivity model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype
s_prime[3,1,type=float] # Predicted next-state belief over the same three verification states
o[3,1,type=int]         # Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms
u[1,type=int]           # Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test
π[3,type=float]         # Policy over u[0..2]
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

# A[o,s] = P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# Digital checks are an imperfect filter: unverified s0 still emits o1 0.32
# (rule gaps let design errors look clean) and fails o0 0.60; digitally verified
# s1 emits o0 0.34 (physical non-determinism and noisy checks) with o1 0.50 and
# o2 0.16; physically validated s2 emits o2 0.60 with o1 0.28 and o0 0.12.
# Rows: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms.
# Columns: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype.
A={
  (0.60, 0.34, 0.12),
  (0.32, 0.50, 0.28),
  (0.08, 0.16, 0.60)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1. This is a rotated loop: u0 early, u2 middle, u1 late.
# Action u[0] = AI edit-and-check CAD loop: fast rule verification moves s0 to
#   s1 (0.62, s0 0.30, s2 0.08); from s1 it reshapes checks without building
#   (s1 0.68, s2 0.18, s0 0.14); at s2 editing a validated design adds churn
#   (s1 0.52, s2 0.38, s0 0.10).
# Action u[1] = simulation and world models: premature before rules are clean
#   (s0 0.68, s1 0.24, s2 0.08); from s1 catches thermal/electrical risks but
#   does not validate physically (s1 0.54, s2 0.38, s0 0.08); at s2 calibrated
#   simulation preserves the validated frontier (s2 0.64, s1 0.30, s0 0.06).
# Action u[2] = build, measure, and test: expensive and failure-prone from s0
#   (s0 0.74, s1 0.18, s2 0.08); from s1 physical measurement validates the
#   prototype (s2 0.58, s1 0.34, s0 0.08); at s2 repeated builds confirm but
#   non-determinism risks regression (s2 0.52, s1 0.38, s0 0.10).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.30, 0.14, 0.10),
    (0.62, 0.68, 0.52),
    (0.08, 0.18, 0.38) ),
  ( (0.68, 0.08, 0.06),
    (0.24, 0.54, 0.30),
    (0.08, 0.38, 0.64) ),
  ( (0.74, 0.08, 0.10),
    (0.18, 0.34, 0.38),
    (0.08, 0.58, 0.52) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; failures are penalized,
# digital passes barely valued (0.05), and physical confirmation carries the
# large payoff (1.55) because build-measure-test is costlier and more
# expert-dependent closer to product.
C={(-1.25, 0.05, 1.55)}

# D: most designs start unverified, with meaningful chance digital checks have
# begun and a small chance a prototype is already validated.
D={(0.56, 0.31, 0.13)}

# E: habit prior tilts toward the AI edit-and-check CAD loop, the cheap familiar lever.
E={(0.44, 0.30, 0.26)}

## Equations

# Generative model over the physical-design verification loop:
#   s_t in {s0 unverified, s1 digitally verified, s2 physically validated}
#   o_t in {o0 verification failures, o1 digital checks pass, o2 physical test confirms}
#   u_t in {u0 AI CAD edit-check, u1 simulation/world models, u2 build, measure, test}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    CAD edit-check u0 resolves rule failures from s0 but churns validated
#    designs; build-measure-test u2 converts digital verification into physical
#    validation from s1 but carries non-deterministic regression at s2; simulation
#    u1 preserves the validated frontier at s2.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A digital pass from s0 is possible through rule gaps, and a physical failure
#    from s1 is possible through non-determinism, so both readouts require updating.
#
# 3. Pragmatic term, expected utility of physical verification with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.25 q(o0 | u) + 0.05 q(o1 | u) + 1.55 q(o2 | u).
#    A design that survives physical test is valued well above one that only passes digital checks.
#
# 4. Epistemic term, expected state information gain about verification stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Physical build-test outcomes are noisy but can separate
#    unverified, digitally verified, and physically validated designs.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.44, 0.30, 0.26), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so an unverified belief favors the CAD loop u0, a
# digitally verified belief favors build-measure-test u2, and a physically
# validated belief favors calibrated simulation u1. Exact t=0/t=1 worked values
# are generated from these committed parameters in evidence/worked_examples/M04.json
# and the manuscript table, not hand-copied here.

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

## Footer

Physical Design Verification Loop v5 - GNN representation of a16z Big Ideas 2027 idea M04 (Shangda Xu, Growth: "The next killer model use case is physical design").
v5.0.0 scholarship enrichment: preference stakes now price physical validation much higher than digital rule passes, reflecting the slower, costlier, more expert-dependent physical loop closer to product.
Illustrative 3x3x3 categorical POMDP; not an empirical model of design cycle time.

## Signature

pending
