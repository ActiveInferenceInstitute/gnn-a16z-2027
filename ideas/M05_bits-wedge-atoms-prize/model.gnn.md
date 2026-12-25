# GNN Model: Bits-to-Atoms Crossing

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bits-to-Atoms Crossing

## ModelAnnotation

A software-native founder in a niche vertical chooses the next crossing step: deepen the bits operating system (u0), deploy AI glasses and teleoperation at partial autonomy (u1), or deploy an owned autonomous machine fleet (u2). The hidden state s is the crossing stage: s0 a bits-only wedge with software ownership and trust but no physical deployment, s1 an assisted atoms deployment generating footage and training data, s2 owned autonomous operations. Observations o are noisy progress readouts - o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work - and the stage is never observed directly, so the team must infer whether its field deployments are actually converting into physical capability. C prefers o2 to o1 to o0, so pragmatic value rewards machines doing the physical work rather than software traction alone, while expected state information gain rewards assisted deployment while the crossing is uncertain because glasses and teleoperation generate the data that resolves it. B encodes the essay's sequencing: from s0 assisted deployment is what produces a physical foothold and training data, whereas committing to an autonomous fleet from a bits-only team mostly stalls, and deepening the software wedge alone slowly loses physical ground; from s1 the autonomous fleet is what converts assisted deployment into owned operations, and at s2 fleet deployment holds and expands those operations while glasses and teleoperation taper off. At the autonomous stage assisted deployment stays within a small expected-free-energy margin of fleet expansion, so the policy keeps a residual teleoperation share instead of freezing. This is an illustrative 3x3x3 categorical POMDP formalizing the crossing decision structure of the essay, not an empirical startup-outcome model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations
s_prime[3,1,type=float] # Predicted next-state belief over the same three crossing stages
o[3,1,type=int]         # Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work
u[1,type=int]           # Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet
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

# A: noisy readout of the startup's bits-to-atoms crossing stage; rows are
# observations, columns are hidden states, and every column sums to 1.
# Rows: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work.
# Columns: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations.
A={
  (0.80, 0.10, 0.10),
  (0.10, 0.80, 0.10),
  (0.10, 0.10, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = deepen the bits operating system: the native wedge, sticky in a
#   bits-only team and slowly losing physical ground once atoms are owned.
# Action u[1] = deploy glasses and teleoperation: converts software ownership into
#   a physical foothold and training data, and tapers once autonomy takes over.
# Action u[2] = deploy an autonomous machine fleet: stalls from a bits-only team,
#   converts assisted deployment into owned operations, and expands them after.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.33, 0.28, 0.19),
    (0.64, 0.20, 0.46),
    (0.03, 0.52, 0.35) ),
  ( (0.87, 0.05, 0.12),
    (0.11, 0.41, 0.35),
    (0.02, 0.54, 0.53) ),
  ( (0.89, 0.15, 0.03),
    (0.09, 0.47, 0.20),
    (0.02, 0.38, 0.77) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# bits-only traction is least preferred, autonomous physical work most preferred.
C={(-1.15, 0.17, 1.08)}

# D: start in the bits-only wedge with vertical software ownership and trust, while
# leaving enough uncertainty about field deployment for observation to matter.
D={(0.75, 0.18, 0.07)}

# E: habit prior tilted toward shipping software, the founding team's native wedge.
E={(0.42, 0.34, 0.24)}

## Equations

# Generative model over the bits-to-atoms crossing:
#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}
#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}
#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
#    Footage that still shows humans doing the work keeps belief on s1 and delays the
#    autonomous fleet commitment until evidence of machine work arrives.
#
# 3. Pragmatic term, expected utility of owned autonomous operations:
#    EU(u) = sum_o q(o | u) C[o] = -1.15 q(o0|u) + 0.17 q(o1|u) + 1.08 q(o2|u).
#
# 4. Epistemic term, expected state information gain about crossing stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    Assisted deployment is informative from s0 because its footage reveals whether
#    the vertical's work is actually automatable with off-the-shelf hardware.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).
#
# Reading: deploy glasses and teleoperation while the team is bits-only or the crossing
# is uncertain, commit to the autonomous fleet once assisted deployment is evidenced,
# and keep expanding owned operations at s2; assisted deployment keeps a real share of
# the mature policy because it stays close in expected free energy to fleet expansion.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=18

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
num_timesteps: 18

## Footer

Bits-to-Atoms Crossing v2 - GNN representation of a16z Big Ideas 2027 idea M05 (Troy Kirwin, Speedrun: "Bits are the wedge, atoms are the prize").
v2 Active Inference refinement: state-contingent bits-OS/teleoperation/fleet policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical startup-outcome model.

## Signature

pending
