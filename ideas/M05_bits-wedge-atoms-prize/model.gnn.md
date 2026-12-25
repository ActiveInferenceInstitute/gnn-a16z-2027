# GNN Model: Bits-to-Atoms Crossing

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bits-to-Atoms Crossing

## ModelAnnotation

A software-native founder in a niche vertical chooses the next crossing step: deepening the bits operating system (u0), deploying AI glasses and teleoperation at partial autonomy (u1), or deploying an owned autonomous machine fleet (u2). The hidden state is the crossing stage: s0 a bits-only wedge with software ownership and trust but no physical deployment, s1 an assisted atoms deployment where glasses and teleoperation generate footage and training data, and s2 owned autonomous operations. Observations are noisy crossing readouts - bits-only traction (o0), partial-autonomy atoms (o1), or autonomous physical work (o2) - and field deployments are sparse, so the founder must infer whether activity is really converting into physical capability. C = (-1.05, 0.20, 1.12) ranks o2 above o1 above o0; B is explicit that deepening the bits OS is sticky in the bits-only wedge (0.84 from s0) and is not the crossing move, while glasses/teleoperation is what carries s0 into assisted deployment (0.60) and generates training data, the autonomous fleet converts assisted deployment into owned operations (0.60 from s1), and once operations are autonomous the bits OS acts as the orchestration/control plane that holds s2 best (0.82 from s2), slightly ahead of fleet expansion (0.75). D = (0.72, 0.20, 0.08) starts mostly in the bits-only wedge because software founding teams begin with software ownership and distribution, and E = (0.40, 0.34, 0.26) mildly favors the native software wedge. The intended policy is a minimal horizon-1 Active Inference policy that crosses with glasses/teleoperation while bits-only, converts to an autonomous fleet once assisted deployment is evidenced, and keeps deepening the bits OS to orchestrate owned operations at maturity. This is an illustrative 3x3x3 categorical POMDP formalizing the crossing decision structure of the essay, not an empirical startup-outcome model.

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

# A[o,s] = P(o | s); rows are observations o[0..2], columns are hidden states
# s[0..2], and every column sums to 1. Crossing readouts are asymmetric: s0
# shows bits-only traction 0.74 but software traction can look like o1 (0.20);
# s1 (assisted deployment) reads partial-autonomy atoms 0.56, but because humans
# still do the physical work in glasses/teleoperation footage it leaks strongly
# back to bits-only-looking o0 (0.28) and forward to o2 (0.16); s2 reads
# autonomous physical work 0.76 with 0.16 leakage to assisted deployment.
# Rows: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work.
# Columns: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations.
A={
  (0.74, 0.28, 0.08),
  (0.20, 0.56, 0.16),
  (0.06, 0.16, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = deepen the bits operating system: strengthens the wedge but does
#   not itself cross (from s0 stays s0 0.84, s1 0.12, s2 0.04); from s1 it
#   supports assisted operations without converting them (stays s1 0.62, s0 0.16,
#   s2 0.22); at s2 it is the orchestration layer that holds owned autonomy best
#   (s2 0.82, s1 0.14, s0 0.04).
# Action u[1] = deploy glasses and teleoperation: the crossing move from s0
#   (s1 0.60, stays s0 0.36, s2 0.04); from s1 more footage improves weekly
#   (s2 0.38, s1 0.52, s0 0.10); at s2 it tapers for edge cases and training
#   (s2 0.54, s1 0.38, s0 0.08).
# Action u[2] = deploy an autonomous machine fleet: stalls from a bits-only team
#   (stays s0 0.80, s1 0.16, s2 0.04); converts assisted deployment into owned
#   operations from s1 (s2 0.60, s1 0.32, s0 0.08); expands/holds s2 from s2
#   with fleet-execution risk (s2 0.75, s1 0.22, s0 0.03).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.84, 0.16, 0.04),
    (0.12, 0.62, 0.14),
    (0.04, 0.22, 0.82) ),
  ( (0.36, 0.10, 0.08),
    (0.60, 0.52, 0.38),
    (0.04, 0.38, 0.54) ),
  ( (0.80, 0.08, 0.03),
    (0.16, 0.32, 0.22),
    (0.04, 0.60, 0.75) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# bits-only traction is least preferred, autonomous physical work most.
C={(-1.05, 0.20, 1.12)}

# D: the team starts in the bits-only wedge with software ownership and trust,
# while leaving real uncertainty about field deployment activity.
D={(0.72, 0.20, 0.08)}

# E: habit prior tilted toward shipping software, the founding team's native wedge.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model over the bits-to-atoms crossing:
#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}
#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}
#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] gives
#    P(o | s') over hidden states.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Footage that still shows humans doing the work keeps belief on s1 and delays
#    the autonomous-fleet commitment until evidence of machine work arrives.
#
# 3. Pragmatic term, expected utility of owned autonomous operations, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -1.05 q(o0|u) + 0.20 q(o1|u) + 1.12 q(o2|u).
#
# 4. Epistemic term, expected state information gain about crossing stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. At pure s0 the crossing action u1 is both EU-best and
#    IG-best (0.140 vs 0.104 for u0 and 0.115 for u2); across the 21x21 simplex,
#    u2 is the most frequent IG-maximal action (114 of 231 points), with u0 at
#    89 and u1 at 28.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.40, 0.34, 0.26), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o0 and posterior
# q0 = sigma(log A[o0,:] + log D) = (0.8952, 0.0941, 0.0108):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.767, 0.167, 0.065)  (0.620, 0.258, 0.122)  -0.462  0.146  -0.316   0.007
#   u1       (0.333, 0.590, 0.077)  (0.417, 0.409, 0.173)  -0.163  0.167   0.005   0.973
#   u2       (0.724, 0.176, 0.100)  (0.593, 0.259, 0.148)  -0.405  0.184  -0.221   0.020
# The policy chooses glasses/teleoperation u1 at t=0 on expected utility; u2's
# slightly larger immediate IG (0.184 vs 0.167) does not offset its poor EU from
# a bits-only belief, so u0 is not a bits-only fallback and u1 is not rejected.
#
# Reading: cross with glasses/teleoperation (u1) while s0 is believed, convert
# with the autonomous fleet (u2) while s1 dominates, and deepen the bits OS (u0)
# as the orchestration layer once s2 dominates. On the 21x21 simplex the
# EFE-optimal counts are u0=25, u1=49, u2=157 (of 231). Pure-state policy is
# sharp at s0/s1: p(u1|s0)=0.991, p(u2|s1)=0.932, p(u0|s2)=0.665 vs 0.287 for
# fleet expansion; at s2 teleoperation has the highest raw IG (0.237) but u0
# wins on EU (0.628 vs 0.579 for u2).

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

Bits-to-Atoms Crossing v3 - GNN representation of a16z Big Ideas 2027 idea M05 (Troy Kirwin, Speedrun: "Bits are the wedge, atoms are the prize").
v3 remediation: corrected bits-OS/glasses-teleop/fleet semantics and policy narrative to match matrices, distinct assisted-deployment observation noise and transition geometry, seeds 0-4 robust state-contingent policy (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical startup-outcome model.

## Signature

pending
