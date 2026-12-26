# GNN Model: Atoms-in-the-Loop Hardware Studio

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Atoms-in-the-Loop Hardware Studio

## ModelAnnotation

A hardware studio engineering lead chooses where the next iteration goes: improve simulation and world models (u0), build a physical test pipeline (u1), or codify master-technician process knowledge and supply capacity (u2). Hidden states are s0 design decoupled from atoms, s1 a partially closed design-build-test loop, and s2 a tight, repeatable atoms-in-the-loop cycle. Observations are late and lossy readouts of physical closure: o0 lossy physical feedback, o1 partial loop closure, and o2 tight physical feedback, with s1 still leaking lossy feedback 0.36 and small early-success o2 leakage 0.08 alongside partial closure 0.56, while tight s2 emits o2 0.62 with o1 0.28 and o0 0.10. Preferences C = (-1.80, 0.05, 1.70) rank o2 above o1 above o0; prior D = (0.70, 0.22, 0.08) starts mostly decoupled because design tools are already strong, and habit E = (0.45, 0.33, 0.22) reflects engineers' bias toward simulation over atoms. Transitions make simulation an amplifier of existing physical evidence (strongest from partial closure s1, where calibrated simulation tightens s2 with 0.56, drifting from atoms if overused at s2), the physical test pipeline the only route putting atoms in the loop from s0, and codification plus supply capacity the repeatable hold on a tight cycle. This is an illustrative 3x3x3 categorical POMDP, not an empirical model of hardware engineering productivity.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop cycle
s_prime[3,1,type=float] # Predicted next-state belief over the same three loop-closure states
o[3,1,type=int]         # Observation: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback
u[1,type=int]           # Action: u[0]=improve simulation and world models, u[1]=build physical test pipeline, u[2]=codify process knowledge and supply capacity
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
# Physical readouts are sparse and asymmetric at partial closure: s1 emits o1
# 0.56 but leaks heavily to o0 (0.36, slow or failed tests) and to o2 (0.08,
# early first-build successes). s0 still emits o0 0.68 but leaks o1 0.24 when a
# first build returns partial evidence; s2 emits o2 0.62 with 0.28 leak to o1
# and 0.10 leak to o0, so tight-loop readouts remain imperfect.
# Rows: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback.
# Columns: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight cycle.
A={
  (0.68, 0.36, 0.10),
  (0.24, 0.56, 0.28),
  (0.08, 0.08, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = improve simulation and world models: from s0 it refines bits only
#   and leaves the studio decoupled (s0 0.76, s1 0.18, s2 0.06); from s1
#   calibrated simulation amplifies existing physical evidence and tightens the
#   loop more strongly (s2 0.56, s1 0.38, s0 0.06); at s2 over-simulation without
#   new atoms drifts back toward partial closure (s2 0.40, s1 0.44, s0 0.16).
# Action u[1] = build physical test pipeline: puts atoms in the loop from s0
#   (s1 0.50, s0 0.40, s2 0.10); from s1 tests add evidence (s1 0.42, s2 0.44,
#   s0 0.14); at s2 testing keeps the cycle grounded but build variance causes
#   partial slips (s2 0.56, s1 0.34, s0 0.10).
# Action u[2] = codify process knowledge and supply capacity: premature from s0
#   because there is no loop evidence to codify (s0 0.82, s1 0.14, s2 0.04);
#   from s1 it captures technician knowledge and capacity (s1 0.46, s2 0.48,
#   s0 0.06); at s2 repeatable capacity holds the tight cycle (s2 0.60, s1 0.32,
#   s0 0.08).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.76, 0.06, 0.16),
    (0.18, 0.38, 0.44),
    (0.06, 0.56, 0.40) ),
  ( (0.40, 0.14, 0.10),
    (0.50, 0.42, 0.34),
    (0.10, 0.44, 0.56) ),
  ( (0.82, 0.06, 0.08),
    (0.14, 0.46, 0.32),
    (0.04, 0.48, 0.60) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; lossy physical feedback is
# penalized, partial closure slightly positive, and tight atoms-in-the-loop
# feedback strongly preferred.
C={(-1.80, 0.05, 1.70)}

# D: frontier design tools are already strong, so the studio starts decoupled
# from atoms with meaningful uncertainty about partial closures already underway.
D={(0.70, 0.22, 0.08)}

# E: engineers' habit tilts toward simulation, which is cheap and familiar but
# does not itself put atoms in the loop.
E={(0.45, 0.33, 0.22)}

## Equations

# Generative model over the hardware studio loop:
#   s_t in {s0 design decoupled from atoms, s1 partially closed loop, s2 tight cycle}
#   o_t in {o0 lossy physical feedback, o1 partial closure, o2 tight physical feedback}
#   u_t in {u0 simulation/world models, u1 physical test pipeline, u2 codify knowledge/supply}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    The physical test pipeline u1 is the route out of decoupled s0; simulation
#    u0 amplifies existing physical evidence from s1 into tighter closure (s2
#    0.56) but drifts from atoms when overused at s2; codification/supply u2
#    holds a tight repeatable cycle.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Because partial closure still emits lossy feedback 0.36 and tight feedback
#    0.08, repeated sparse measurements are needed to distinguish s1 from its neighbors.
#
# 3. Pragmatic term, expected utility of loop closure with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.80 q(o0 | u) + 0.05 q(o1 | u) + 1.70 q(o2 | u).
#    Closing the loop with atoms in it is valued; fast bits-only iteration is not.
#
# 4. Epistemic term, expected state information gain about loop closure:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. The stochastic spread of simulation and test transitions
#    makes outcomes from ambiguous beliefs separate decoupled, partial, and tight loops.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.45, 0.33, 0.22), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a decoupled belief favors the physical test
# pipeline u1, a partial-loop belief favors calibrated simulation u0, and a tight
# belief favors codification and supply capacity u2. Exact t=0/t=1 worked values
# are generated from these committed parameters in
# evidence/worked_examples/M02.json and the manuscript table, not hand-copied here.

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

Atoms-in-the-Loop Hardware Studio v5 - GNN representation of a16z Big Ideas 2027 idea M02 (Christian Keil, American Dynamism: "Superhuman hardware engineering").
v5.0.0 scholarship enrichment: calibrated simulation now converts partial physical closure into tight closure more strongly, while bits-only simulation from s0 remains decoupled and s2 over-simulation drifts from atoms.
Illustrative 3x3x3 categorical POMDP; not an empirical model of hardware engineering productivity.

## Signature

pending
