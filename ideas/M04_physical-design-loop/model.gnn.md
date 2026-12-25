# GNN Model: Physical Design Verification Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Physical Design Verification Loop

## ModelAnnotation

A physical-design engineer or AI design agent chooses the next verification step for a hardware design: run the AI edit-and-check CAD loop (u0), run simulation and world models (u1), or build, measure, and test a prototype (u2). The hidden state s is the design's verification stage: s0 unverified, s1 digitally verified, s2 physically validated at the frontier. Observations o are noisy readouts of verification - o0 verification failures, o1 digital checks pass, o2 physical test confirms - and the stage is never observed directly, because a design can pass every digital check and still fail in the physical world. C prefers o2 to o1 to o0, so pragmatic value rewards a design that survives physical test, while expected information gain rewards the cheap CAD loop while failure modes are still unclear. B encodes the essay's loop: the CAD edit-check cycle is what resolves rule-level failures and carries an unverified design into digital verification; simulation and world models become the fast iteration lever once the design has a physically validated baseline to calibrate against, but simulating before the rules are right validates the wrong design; and build-measure-test is what converts digital verification into physical validation, adding little once the prototype is already validated. At the validated frontier the policy stays soft, because simulation, re-verification builds, and the CAD loop remain within a small expected-free-energy margin. This is an illustrative 3x3x3 categorical POMDP formalizing the verification-loop decision structure of the essay, not an empirical model of engineering cycle time.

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

# A: noisy readout of the design's verification stage; rows are observations,
# columns are hidden states, and every column sums to 1.
# Rows: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms.
# Columns: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype.
A={
  (0.80, 0.10, 0.10),
  (0.10, 0.80, 0.10),
  (0.10, 0.10, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = AI edit-and-check CAD loop: fast rule-level verification that
#   resolves failures in an unverified design, but it cannot catch physics and
#   loses value once the design is physically grounded.
# Action u[1] = simulation and world models: premature before the rules are right,
#   and the fast iteration lever once a validated baseline calibrates the models.
# Action u[2] = build, measure, and test: expensive and failure-prone on an
#   unverified design, and what converts digital verification into physical proof.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.31, 0.25, 0.18),
    (0.66, 0.21, 0.44),
    (0.03, 0.54, 0.38) ),
  ( (0.89, 0.16, 0.05),
    (0.09, 0.47, 0.26),
    (0.02, 0.37, 0.69) ),
  ( (0.86, 0.05, 0.08),
    (0.12, 0.42, 0.32),
    (0.02, 0.53, 0.60) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# verification failures are least preferred, a physically confirmed design most.
C={(-1.15, 0.14, 1.15)}

# D: start mostly unverified, before the edit-check-test loop has run.
D={(0.66, 0.26, 0.08)}

# E: nearly flat habit prior across the three loop actions.
E={(0.36, 0.33, 0.31)}

## Equations

# Generative model over the physical-design verification loop:
#   s_t in {s0 unverified, s1 digitally verified, s2 physically validated}
#   o_t in {o0 verification failures, o1 digital checks pass, o2 physical test confirms}
#   u_t in {u0 AI CAD loop, u1 simulation/world models, u2 build, measure, test}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
#    A physical test that fails after digital checks pass moves belief back to s1 and
#    re-opens the CAD and simulation phases instead of repeating expensive builds.
#
# 3. Pragmatic term, expected utility of a confirmed design:
#    EU(u) = sum_o q(o | u) C[o] = -1.15 q(o0|u) + 0.14 q(o1|u) + 1.15 q(o2|u).
#
# 4. Epistemic term, expected state information gain about verification stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    The CAD loop is informative while failure modes are unknown because its outcome
#    distinguishes a design with rule-level errors from one that only lacks physics.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).
#
# Reading: run the CAD loop while s0 is believed, build and measure once the design is
# digitally verified, and simulate at the physically validated frontier where the world
# model is calibrated; at s2 the policy is deliberately soft because re-verification
# builds and CAD checks stay within a small margin of simulation.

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

Physical Design Verification Loop v2 - GNN representation of a16z Big Ideas 2027 idea M04 (Shangda Xu, Growth: "The next killer model use case is physical design").
v2 Active Inference refinement: state-contingent CAD/simulate/build-test policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical model of design cycle time.

## Signature

pending
