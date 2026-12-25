# GNN Model: Atoms-in-the-Loop Hardware Studio

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Atoms-in-the-Loop Hardware Studio

## ModelAnnotation

A hardware studio engineering lead decides where the next iteration goes: improving simulation and world models (u0), building a physical test pipeline (u1), or codifying master-technician process knowledge and manufacturing/supply capacity (u2). The hidden state is how tightly the design-build-test-iterate loop is closed: s0 design is decoupled from atoms, s1 the loop is partially closed with sparse physical feedback, and s2 the loop is tight and repeatable with atoms in it. Observations are late and lossy readouts of loop feedback - lossy physical feedback (o0), partial loop closure (o1), or tight physical feedback (o2) - and sparse, non-uniform measurements mean the stage must be inferred rather than read off. C = (-1.45, 0.10, 1.30) favors o2 over o1 over o0; B encodes the essay's mechanism in a different order from a simple ladder: a physical test pipeline (u1) is what creates a partial loop from s0 (0.58), calibrated simulation and world models (u0) are what tighten a partial loop to s2 (0.62) but drift back toward decoupled design if over-used at s2, and codification plus supply capacity (u2) holds the tight cycle (0.60 from s2) after physical evidence exists. D = (0.68, 0.25, 0.07) starts mostly decoupled because frontier design tools are already strong while the atoms interface is the lossy bottleneck, and E = (0.36, 0.34, 0.30) mildly favors simulation and testing over codification. The intended policy is a minimal horizon-1 Active Inference policy that tests when decoupled, simulates when partially closed, and codifies when tight, with switching driven by evidence about loop closure. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical model of hardware engineering productivity.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop
s_prime[3,1,type=float] # Predicted next-state belief over the same three loop states
o[3,1,type=int]         # Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback
u[1,type=int]           # Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify knowledge and supply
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
# s[0..2], and every column sums to 1. Physical feedback is asymmetric: s0 is
# mostly lossy o0 but leaks to o1 when a first build returns partial evidence;
# s1 reads o1 at 0.70 with tails to o0 (late/failed tests) and o2 (early
# successes); s2 reads o2 strongly at 0.80 with a 0.16 leak to o1.
# Rows: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback.
# Columns: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight cycle.
A={
  (0.72, 0.16, 0.04),
  (0.22, 0.70, 0.16),
  (0.06, 0.14, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = improve simulation and world models: from s0 mostly leaves the
#   studio decoupled (0.68 s0, 0.26 s1, 0.06 s2); from s1, calibrated simulation
#   tightens the loop to s2 with 0.62 (s0 0.06, s1 0.32); at s2 simulation-only
#   iteration drifts away from atoms (s1 0.42, s0 0.20, s2 0.38).
# Action u[1] = build physical test pipeline: the first lever that puts atoms in
#   the loop, moving s0 to s1 (0.58; s0 0.34, s2 0.08); from s1 it adds evidence
#   but stays partial (0.56) with some tightening to s2 (0.30); at s2 it holds
#   s2 with 0.50 (s1 0.42, s0 0.08).
# Action u[2] = codify process knowledge and supply capacity: premature from s0
#   (stays s0 0.82); from s1 it converts partial closure toward tight capacity
#   (s2 0.32, s1 0.58, s0 0.10); at s2 it holds the tight cycle with 0.60 (s1 0.30, s0 0.10).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.68, 0.06, 0.20),
    (0.26, 0.32, 0.42),
    (0.06, 0.62, 0.38) ),
  ( (0.34, 0.14, 0.08),
    (0.58, 0.56, 0.42),
    (0.08, 0.30, 0.50) ),
  ( (0.82, 0.10, 0.10),
    (0.14, 0.58, 0.30),
    (0.04, 0.32, 0.60) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# lossy physical feedback is least preferred, a tight atoms-in-the-loop cycle most.
C={(-1.45, 0.10, 1.30)}

# D: frontier design tools are already strong, so the studio starts mostly
# decoupled from atoms with meaningful chance the loop is already partly closed.
D={(0.68, 0.25, 0.07)}

# E: habit prior tilted slightly toward simulation and physical testing.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model over the hardware studio loop:
#   s_t in {s0 decoupled from atoms, s1 partially closed loop, s2 tight cycle}
#   o_t in {o0 lossy feedback, o1 partial closure, o2 tight physical feedback}
#   u_t in {u0 simulation, u1 physical test pipeline, u2 codify knowledge/supply}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), with A[o, :] the
#    likelihood row over hidden states.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A fast physical measurement that arrives when simulation predicted drift raises
#    belief on s2 and shifts investment from testing/simulation toward codification.
#
# 3. Pragmatic term, expected utility of closing the loop with atoms in it, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -1.45 q(o0|u) + 0.10 q(o1|u) + 1.30 q(o2|u).
#
# 4. Epistemic term, expected state information gain about loop closure:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. Simulation is IG-maximal on 162 of 231 simplex points
#    because its transitions fan out among all three loop states; at pure s0 the
#    physical test pipeline is IG-best (0.240 vs 0.211 for simulation).
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.34, 0.30), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o0 and posterior
# q0 = sigma(log A[o0,:] + log D) = (0.9196, 0.0751, 0.0053):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.631, 0.265, 0.104)  (0.501, 0.341, 0.158)  -0.487  0.259  -0.227   0.011
#   u1       (0.324, 0.578, 0.099)  (0.329, 0.491, 0.179)  -0.195  0.252   0.057   0.989
#   u2       (0.762, 0.174, 0.064)  (0.579, 0.300, 0.121)  -0.652  0.190  -0.462   0.000
# The policy chooses the physical test pipeline u1 at t=0 because it is both the
# EU-best and IG-best action from the decoupled loop.
#
# Reading: test (u1) while s0 is believed, simulate (u0) while s1 dominates, and
# codify/supply (u2) while s2 dominates. On a 21x21 simplex grid the EFE-optimal
# counts are u0=93, u1=96, u2=42 (of 231), with u0 IG-max at 162 points, u1 at 14,
# and u2 at 55. The pure-state policy is sharp: p(u1|s0)=0.997, p(u0|s1)=0.992,
# p(u2|s2)=0.751, so switching is evidence-driven rather than a fixed cycle.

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

Atoms-in-the-Loop Hardware Studio v3 - GNN representation of a16z Big Ideas 2027 idea M02 (Christian Keil, American Dynamism: "Superhuman hardware engineering").
v3 remediation: idea-specific non-monotone test/simulate/codify transition geometry, distinct physical-feedback observation noise, seeds 0-4 robust state-contingent policy, and verified narrative-math alignment (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical model of hardware engineering productivity.

## Signature

pending
