# GNN Model: Bits-to-Atoms Crossing

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bits-to-Atoms Crossing

## ModelAnnotation

A software-native founder in a niche vertical chooses the next crossing step: deepen the bits operating system (u0), deploy AI glasses and teleoperation at partial autonomy (u1), or deploy an owned autonomous machine fleet (u2). Hidden states are s0 a bits-only wedge with software ownership and trust, s1 an assisted atoms deployment using glasses and teleoperation, and s2 owned autonomous operations. Observations are noisy crossing readouts: o0 bits-only traction, o1 partial-autonomy atoms, and o2 autonomous physical work, where s1 leaks to bits-only-looking o0 because humans still do the physical work and s2 still emits o1 for edge-case teleoperation. Preferences C = (-1.10, 0.15, 1.25) rank o2 above o1 above o0; prior D = (0.66, 0.25, 0.09) starts mostly in the bits-only wedge, and habit E = (0.48, 0.30, 0.22) reflects a software team's bias toward its native bits stack. Transitions are rotated: glasses and teleoperation u1 open the wedge from s0 and convert more strongly from assisted deployment to owned operations as weekly footage and teleoperation data accumulate, the autonomous fleet u2 converts assisted deployment from s1 into owned operations, and the bits OS u0 becomes the orchestration control plane that holds autonomy at s2; premature fleet deployment stalls at s0. This is an illustrative 3x3x3 categorical POMDP, not an empirical startup-outcome model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations
s_prime[3,1,type=float] # Predicted next-state belief over the same three crossing states
o[3,1,type=int]         # Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work
u[1,type=int]           # Action: u[0]=deepen bits operating system, u[1]=deploy glasses and teleoperation, u[2]=deploy autonomous machine fleet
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
# Crossing readouts are asymmetric and video-heavy: s1 emits o1 only 0.46 with
# strong leak to o0 0.22 (humans still perform physical work) and o2 0.32
# (partial-autonomy demos look autonomous); s2 emits o2 0.62 but still emits o1
# 0.33 for edge-case teleoperation; s0 emits o0 0.74 with o1 0.21 and o2 0.05.
# Rows: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work.
# Columns: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations.
A={
  (0.74, 0.22, 0.05),
  (0.21, 0.46, 0.33),
  (0.05, 0.32, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1. This is a rotated crossing: u1 early, u2 middle, u0 late.
# Action u[0] = deepen the bits operating system: sticky in a bits-only team
#   (s0 0.80, s1 0.16, s2 0.04); from s1 it supports orchestration without adding
#   atoms (s1 0.64, s2 0.22, s0 0.14); at s2 it is the control plane that holds
#   owned autonomy best (s2 0.76, s1 0.20, s0 0.04).
# Action u[1] = deploy glasses and teleoperation: the crossing wedge from s0
#   (s1 0.58, s0 0.34, s2 0.08); from s1 weekly footage and teleoperation data
#   accelerate the conversion to owned autonomy (s2 0.50, s1 0.42, s0 0.08); at
#   s2 teleoperation tapers to edge cases (s2 0.56, s1 0.38, s0 0.06).
# Action u[2] = deploy an autonomous machine fleet: premature from bits-only
#   (s0 0.76, s1 0.18, s2 0.06); from s1 it converts assisted data into owned
#   operations (s2 0.62, s1 0.32, s0 0.06); at s2 fleet expansion carries
#   execution risk (s2 0.68, s1 0.24, s0 0.08).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.80, 0.14, 0.04),
    (0.16, 0.64, 0.20),
    (0.04, 0.22, 0.76) ),
  ( (0.34, 0.08, 0.06),
    (0.58, 0.42, 0.38),
    (0.08, 0.50, 0.56) ),
  ( (0.76, 0.06, 0.08),
    (0.18, 0.32, 0.24),
    (0.06, 0.62, 0.68) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; bits-only traction is least
# preferred, partial-autonomy atoms modestly positive, autonomous physical work
# most preferred.
C={(-1.10, 0.15, 1.25)}

# D: the team starts in the bits-only wedge with software ownership and trust,
# while leaving real uncertainty about field deployment activity.
D={(0.66, 0.25, 0.09)}

# E: habit prior tilts toward shipping software, the founding team's native wedge.
E={(0.48, 0.30, 0.22)}

## Equations

# Generative model over the bits-to-atoms crossing:
#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}
#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}
#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    Glasses/teleoperation u1 is the route out of the bits-only wedge and, once
#    footage accumulates, the stronger converter from assisted deployment to
#    owned autonomy; the autonomous fleet u2 also converts assisted deployment
#    into owned operations, and bits-OS work u0 holds autonomy as an orchestration
#    layer while remaining sticky in s0 and premature fleet deployment stalls in s0.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Footage that still shows humans working leaks toward o0/o1, and edge-case
#    teleoperation at s2 emits o1, so crossing depth must be updated over time.
#
# 3. Pragmatic term, expected utility of owned autonomous operations with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.10 q(o0 | u) + 0.15 q(o1 | u) + 1.25 q(o2 | u).
#    Physical work done by owned autonomous machines is the valued outcome.
#
# 4. Epistemic term, expected state information gain about crossing stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Transition uncertainty separates bits-only traction,
#    assisted deployment, and autonomous operations.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.48, 0.30, 0.22), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a bits-only belief favors glasses/teleoperation
# u1, an assisted-deployment belief favors the autonomous fleet u2, and an
# owned-operations belief favors bits-OS orchestration u0. Exact t=0/t=1 worked
# values are generated from these committed parameters in
# evidence/worked_examples/M05.json and the manuscript table, not hand-copied here.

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

Bits-to-Atoms Crossing v5 - GNN representation of a16z Big Ideas 2027 idea M05 (Troy Kirwin, Speedrun: "Bits are the wedge, atoms are the prize").
v5.0.0 scholarship enrichment: weekly glasses/teleoperation footage now strengthens the assisted-to-autonomous conversion, reflecting the essay's claim that every hour of frontline footage trains the eventual robot.
Illustrative 3x3x3 categorical POMDP; not an empirical startup-outcome model.

## Signature

pending
