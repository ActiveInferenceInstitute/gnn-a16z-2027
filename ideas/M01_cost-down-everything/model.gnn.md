# GNN Model: Cost-Down Learning Curve

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Cost-Down Learning Curve

## ModelAnnotation

A hardware program lead chooses the next industrialization move in a cost-down program: pilot a small batch (u0), commit production volume (u1), or verticalize and automate (u2). Hidden states are s0 early-and-expensive with an unproven learning rate, s1 learning-rate-proven volume scaling, and s2 a mature low-cost equilibrium. Observations are noisy cost-trajectory readouts where o0 signals high cost pressure, o1 an emerging cost decline, and o2 a low-cost equilibrium; o1 is deliberately ambiguous because supplier or product-mix effects can mimic a decline at s0 and pricing noise can produce o1 at s2. Preferences C = (-2.30, -0.15, 2.20) rank o2 above o1 above o0; prior D = (0.58, 0.28, 0.14) starts mostly early-and-expensive, and habit E = (0.34, 0.42, 0.24) tilts toward committing volume. Transitions encode the essay's asymmetry: a cheap pilot proves the learning rate from s0, repeated pilots without volume commitment erode scaling and mature equilibrium, volume commitment carries s1 into s2 while failing expensively if locked into an unproven design at s0, and automation resolves the cost floor at s2 while premature automation strands capital at s0. This is an illustrative 3x3x3 categorical POMDP, not an empirical cost model or forecast for any hardware category.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=early/expensive unproven learning rate, s[1]=learning rate proven/volume scaling, s[2]=mature low-cost equilibrium
s_prime[3,1,type=float] # Predicted next-state belief over the same three cost-down regimes
o[3,1,type=int]         # Observation: o[0]=high cost pressure, o[1]=ambiguous emerging decline, o[2]=low-cost equilibrium
u[1,type=int]           # Action: u[0]=pilot small batch, u[1]=commit production volume, u[2]=verticalize and automate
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

# A[o,s] = P(o | s); rows are o[0..2], columns are s[0..2], every column sums to 1.
# o[1] (emerging cost decline) is the least diagnostic readout: transient supplier
# or product-mix effects produce it at s0 (0.36), scaling noise and partial
# learning produce it at s1 (0.52), and pricing or mix artifacts still produce it
# at s2 (0.26). By contrast o0 anchors s0 (0.58 vs 0.30/0.06) and o2 anchors s2
# (0.68 vs 0.06/0.18). This makes a visible decline insufficient evidence of a
# proven learning curve.
# Rows: o[0]=high cost pressure, o[1]=emerging cost decline, o[2]=low-cost equilibrium.
# Columns: s[0]=early and expensive, s[1]=learning rate proven and scaling, s[2]=mature low cost.
A={
  (0.58, 0.30, 0.06),
  (0.36, 0.52, 0.26),
  (0.06, 0.18, 0.68)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = pilot small batch: cheap proof of the learning rate. From s0 it
#   moves to s1 with 0.48 (stays s0 0.42, s2 0.10); from s1 repeated pilots
#   without volume commitment erode scaling (s1 0.52, s0 0.22, s2 0.26); at s2
#   low-volume tinkering erodes equilibrium (s2 0.56, s1 0.38, s0 0.06).
# Action u[1] = commit volume: capital-heavy bet on the learning curve. From s0
#   premature commitment mostly locks capital into s0 (0.58) with 0.34 to s1 and
#   0.08 to s2; from s1 it carries scaling into s2 with 0.52 (s1 0.36, s0 0.12);
#   at s2 sustaining volume holds low cost with 0.68 (s1 0.26, s0 0.06).
# Action u[2] = verticalize and automate: premature automation at s0 freezes an
#   unproven design (s0 0.80, s1 0.14, s2 0.06); from s1 it consolidates process
#   gains partway (s2 0.34, s1 0.46, s0 0.20); at s2 it resolves the cost floor
#   and holds equilibrium with 0.78 (s1 0.18, s0 0.04).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.42, 0.22, 0.06),
    (0.48, 0.52, 0.38),
    (0.10, 0.26, 0.56) ),
  ( (0.58, 0.12, 0.06),
    (0.34, 0.36, 0.26),
    (0.08, 0.52, 0.68) ),
  ( (0.80, 0.20, 0.04),
    (0.14, 0.46, 0.18),
    (0.06, 0.34, 0.78) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; a high cost pressure is heavily
# penalized, an ambiguous emerging decline is still mildly negative, and a
# low-cost equilibrium carries the large positive payoff.
C={(-2.30, -0.15, 2.20)}

# D: program starts mostly early and expensive, with real uncertainty whether a
# learning rate has been proven and a smaller chance of mature scale.
D={(0.58, 0.28, 0.14)}

# E: habit prior tilts toward committing volume, reflecting the engineering
# culture that internalized the volume-led learning-curve lesson.
E={(0.34, 0.42, 0.24)}

## Equations

# Generative model over the cost-down program:
#   s_t in {s0 early/expensive, s1 learning rate proven and scaling, s2 mature low cost}
#   o_t in {o0 high cost pressure, o1 ambiguous emerging decline, o2 low-cost equilibrium}
#   u_t in {u0 pilot small batch, u1 commit volume, u2 verticalize and automate}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    B makes the pilot a cheap proof step out of s0 but erodes scale when repeated
#    without volume commitment, volume commitment the scaling engine from s1, and
#    automation the consolidation lever at s2, with premature commitment or
#    automation locking capital in s0 and a visible o1 decline requiring
#    confirmation because A lets s0/s1/s2 all emit it.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    An o1 readout could be a transient supplier or mix effect, so o0 or o2
#    readouts are needed to move belief decisively between s0, s1, and s2.
#
# 3. Pragmatic term, expected utility of cost-down progress with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.30 q(o0 | u) - 0.15 q(o1 | u) + 2.20 q(o2 | u).
#    High cost pressure is penalized; genuinely low unit cost dominates the payoff.
#
# 4. Epistemic term, expected state information gain about the learning stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. The ambiguous o1 readout makes distinguishing proven
#    scaling from an early cost artifact and from mature pricing informative.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.34, 0.42, 0.24), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a strong s0 belief favors piloting (u0), a strong
# s1 belief favors committing volume (u1), and a strong s2 belief favors
# automation (u2); the pilot's optimal region is narrow and the mixed prior with
# its volume-commitment habit favors u1 or u2 early. Exact t=0/t=1 worked values
# are generated from these committed parameters in evidence/worked_examples/M01.json
# and the manuscript table, not hand-copied here.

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

## Footer

Cost-Down Learning Curve v5 - GNN representation of a16z Big Ideas 2027 idea M01 (Jess Leão, American Dynamism: "Cost down everything").
v5.0.0 scholarship enrichment: repeated pilots without volume now explicitly erode scaling and mature equilibrium, matching the essay's emphasis that volume commitment makes the learning curve work.
Illustrative 3x3x3 categorical POMDP; not an empirical cost model or forecast.

## Signature

pending
