# GNN Model: Physical Design Verification Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Physical Design Verification Loop

## ModelAnnotation

A physical-design engineer or AI design agent chooses the next verification step for an electrical or mechanical design: run the AI edit-and-check CAD loop (u0), run simulation and world models (u1), or build, measure, and test a prototype (u2). The hidden state is the design's verification stage: s0 unverified, s1 digitally verified by spelled-out rules and checks, and s2 physically validated at the frontier. Observations are noisy verification readouts - verification failures (o0), digital checks passing (o1), or a physical test confirming the prototype (o2) - and passing every digital check does not guarantee survival in a non-uniform physical world, so the stage must be inferred. C = (-1.30, 0.12, 1.25) ranks o2 above o1 above o0; B differs from a simple stage ladder: fast CAD edit-checks resolve rule failures from s0 to s1 (0.59), build-measure-test converts digital verification into physical validation (0.60 from s1), and simulation/world models are calibrated at the validated frontier where they preserve s2 (0.72 from s2), while simulation before the rules are right and CAD at the validated frontier mostly waste effort or slip back. D = (0.64, 0.27, 0.09) starts mostly unverified with meaningful mass on digitally verified designs so the first readout can change the action, and E = (0.36, 0.33, 0.31) is nearly flat across the three loop levers. The intended policy is a minimal horizon-1 Active Inference policy that edits and checks from the unverified corner, builds and tests once digital checks pass, and simulates to iterate at the validated frontier; physical non-determinism (the same file can produce slightly different parts) makes build-test outcomes informative but noisy. This is an illustrative 3x3x3 categorical POMDP formalizing the verification-loop decision structure of the essay, not an empirical model of engineering cycle time.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=unverified, s[1]=digitally verified, s[2]=physically validated
s_prime[3,1,type=float] # Predicted next-state belief over the same three verification stages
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

# A[o,s] = P(o | s); rows are observations o[0..2], columns are hidden states
# s[0..2], and every column sums to 1. Verification readouts are asymmetric:
# s0 (unverified) emits failures o0 0.84 with 0.12 apparent digital progress and
# 0.04 o2 leakage; s1 (digitally verified) emits o1 0.52, but physical
# non-determinism and noisy checks leave 0.32 chance of a failure readout and
# 0.16 apparent physical-confirmation leakage; s2 (physically validated) emits
# o2 0.76 with 0.16 digital-pass noise and 0.08 failure leakage. Columns are
# s0=(0.84,0.12,0.04), s1=(0.32,0.52,0.16), and s2=(0.08,0.16,0.76).
# Rows: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms.
# Columns: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype.
A={
  (0.84, 0.32, 0.08),
  (0.12, 0.52, 0.16),
  (0.04, 0.16, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = AI edit-and-check CAD loop: fast rule-level verification that
#   moves s0 to s1 with 0.59 (stays s0 0.36, s2 0.05); from s1 it mostly rechecks
#   rules (s1 0.68, s0 0.22, s2 0.10); at s2 it adds little and can slip back to
#   digital re-checking (s1 0.48, s0 0.16, s2 0.36).
# Action u[1] = simulation and world models: premature from s0 (stays s0 0.74);
#   from s1 it catches thermal/electrical risks but does not replace physical
#   test (stays s1 0.72, s2 0.18, s0 0.10); at s2 the calibrated world model
#   preserves the validated frontier with 0.72 (s1 0.23, s0 0.05).
# Action u[2] = build, measure, and test: expensive and failure-prone from s0
#   (stays s0 0.78); from s1 it converts digital verification into physical
#   validation with 0.60 (s1 0.32, s0 0.08); at s2 repeated builds confirm with
#   0.58 but physical non-determinism risks regression (s1 0.34, s0 0.08).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.36, 0.22, 0.16),
    (0.59, 0.68, 0.48),
    (0.05, 0.10, 0.36) ),
  ( (0.74, 0.10, 0.05),
    (0.21, 0.72, 0.23),
    (0.05, 0.18, 0.72) ),
  ( (0.78, 0.08, 0.08),
    (0.17, 0.32, 0.34),
    (0.05, 0.60, 0.58) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# verification failures are least preferred, a physically confirmed design most.
C={(-1.30, 0.12, 1.25)}

# D: most designs start unverified, with meaningful chance digital checks have
# already begun and a small chance a prototype is already validated.
D={(0.64, 0.27, 0.09)}

# E: nearly flat habit prior across edit-check, simulation, and build-test.
E={(0.36, 0.33, 0.31)}

## Equations

# Generative model over the physical-design verification loop:
#   s_t in {s0 unverified, s1 digitally verified, s2 physically validated}
#   o_t in {o0 verification failures, o1 digital checks pass, o2 physical test confirms}
#   u_t in {u0 AI CAD loop, u1 simulation/world models, u2 build, measure, test}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] is the
#    likelihood row over hidden states.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A physical test that fails after digital checks pass moves belief back toward s1
#    and re-opens CAD or simulation checks instead of blindly repeating expensive builds.
#
# 3. Pragmatic term, expected utility of a confirmed design, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -1.30 q(o0|u) + 0.12 q(o1|u) + 1.25 q(o2|u).
#
# 4. Epistemic term, expected state information gain about verification stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. At pure s0 the CAD loop is IG-best (0.183 vs 0.175 for
#    simulation and 0.164 for build-test); across the simplex build-measure-test
#    is IG-maximal on 193 of 231 points because physical tests resolve
#    non-determinism and verification status.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.33, 0.31), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o0 and posterior
# q0 = sigma(log A[o0,:] + log D) = (0.8517, 0.1369, 0.0114):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.339, 0.601, 0.060)  (0.482, 0.363, 0.156)  -0.388  0.188  -0.200   0.909
#   u1       (0.645, 0.280, 0.075)  (0.637, 0.235, 0.128)  -0.640  0.217  -0.423   0.024
#   u2       (0.676, 0.192, 0.131)  (0.640, 0.202, 0.158)  -0.611  0.257  -0.353   0.068
# The policy chooses the CAD loop u0 at t=0 on expected utility; build-test has
# slightly higher immediate IG (0.257) but much lower EU from the unverified
# belief, while at s1 build-test is both EU-best and IG-best.
#
# Reading: edit-and-check (u0) while s0 is believed, build-measure-test (u2)
# while s1 dominates, and simulate (u1) while s2 dominates. On a 21x21 simplex
# grid the EFE-optimal counts are u0=24, u1=61, u2=146 (of 231), and IG-maximal
# counts are u0=16, u1=22, u2=193. Pure-state policy is sharp: p(u0|s0)=0.994,
# p(u2|s1)=1.000, p(u1|s2)=0.874; at s2 simulation wins on EU (0.536 vs 0.367
# for build-test) even though CAD/build carry higher raw state information gain.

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

Physical Design Verification Loop v3 - GNN representation of a16z Big Ideas 2027 idea M04 (Shangda Xu, Growth: "The next killer model use case is physical design").
v3 remediation: idea-specific non-monotone CAD/build/simulation transition geometry, physical-nondeterminism observation noise, seeds 0-4 robust state-contingent policy, and verified narrative-math alignment (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical model of design cycle time.

## Signature

pending
