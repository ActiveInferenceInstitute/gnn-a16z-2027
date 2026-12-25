# GNN Model: Cost-Down Learning Curve

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Cost-Down Learning Curve

## ModelAnnotation

A hardware program lead chooses each step among piloting a small batch (u0), committing production volume (u1), and verticalizing plus automating production (u2) to drive unit cost down. The hidden state is the program's position on the cost-down curve: s0 is early and expensive with an unproven learning rate, s1 has a proven learning rate and is scaling with committed volume, and s2 is a mature low-cost equilibrium. The lead sees only noisy cost-trajectory readouts - high cost pressure (o0), an emerging cost decline (o1), or a low-cost equilibrium (o2) - and an apparent decline can be a transient supplier or mix effect, so the state must be inferred before capital is committed. C = (-2.00, 0.14, 1.65) ranks o2 above o1 above o0, while B encodes the essay's asymmetry: piloting is the cheap way to prove a learning rate from s0, committing volume converts a proven rate into scaling and has a real chance to hold s2, and verticalizing/automating resolves the remaining cost floor best once mature; premature commitment or automation mostly strands the program in s0. D = (0.62, 0.26, 0.12) starts mostly early but leaves meaningful uncertainty about whether learning is already proven, and E = (0.36, 0.36, 0.28) mildly favors the two volume-side levers. The design intent is a minimal horizon-1 Active Inference policy that pilots while s0 dominates, commits volume while s1 dominates, and automates while s2 dominates, switching as cost readouts change the belief rather than on a fixed schedule. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical cost model or a forecast for any hardware category.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost
s_prime[3,1,type=float] # Predicted next-state belief over the same three stages
o[3,1,type=int]         # Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium
u[1,type=int]           # Action: u[0]=pilot small batch, u[1]=commit volume, u[2]=verticalize/automate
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
# s[0..2], and every column sums to 1. Cost readouts are asymmetric: s0 and s2
# read fairly cleanly, while s1 (proven and scaling) leaks to both o0 and o2
# because a transient supplier or product-mix effect can mimic a cost change.
# Rows: o[0]=high cost pressure, o[1]=emerging cost decline, o[2]=low-cost equilibrium.
# Columns: s[0]=early and expensive, s[1]=proven and scaling, s[2]=mature low cost.
A={
  (0.80, 0.12, 0.04),
  (0.15, 0.76, 0.14),
  (0.05, 0.12, 0.82)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = pilot small batch: cheap proof of the learning rate; from s0 it
#   moves to s1 with 0.56 (stays s0 0.38, reaches s2 0.06), while from s1 or s2
#   it is a low-volume distraction that slips back toward s0 (0.46 from s1) or s1
#   (0.48 from s2).
# Action u[1] = commit volume: premature from s0 (stays s0 0.76); from s1 it
#   carries the learning curve forward (s2 0.46, s1 0.46, s0 0.08); at s2 it
#   holds low cost with 0.56 but slips to scaling 0.36 more often than automation.
# Action u[2] = verticalize and automate: premature from s0 (stays s0 0.84);
#   from s1 it advances to s2 0.44 while trailing volume commitment; at s2 it
#   resolves the cost floor and holds s2 with 0.64 (s1 0.30, s0 0.06).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.38, 0.46, 0.30),
    (0.56, 0.40, 0.48),
    (0.06, 0.14, 0.22) ),
  ( (0.76, 0.08, 0.08),
    (0.20, 0.46, 0.36),
    (0.04, 0.46, 0.56) ),
  ( (0.84, 0.14, 0.06),
    (0.13, 0.42, 0.30),
    (0.03, 0.44, 0.64) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# high cost pressure is least preferred, low-cost equilibrium most preferred.
C={(-2.00, 0.14, 1.65)}

# D: the program starts mostly early and expensive, with real uncertainty about
# whether the learning rate is already proven and a smaller chance it is mature.
D={(0.62, 0.26, 0.12)}

# E: mild habit prior, slightly tilted toward piloting and committing volume.
E={(0.36, 0.36, 0.28)}

## Equations

# Generative model over the cost-down program:
#   s_t in {s0 early/expensive, s1 proven and scaling, s2 mature low cost}
#   o_t in {o0 high cost pressure, o1 emerging decline, o2 low-cost equilibrium}
#   u_t in {u0 pilot, u1 commit volume, u2 verticalize/automate}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where the row A[o, :]
#    gives P(o | s') over hidden states and q(o0 | u) is the predicted
#    high-cost-pressure probability for action u.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A surprising o0 after a pilot pulls belief back toward s0 and delays further
#    volume commitment until the decline is re-confirmed.
#
# 3. Pragmatic term, expected utility of lower unit cost, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -2.00 q(o0|u) + 0.14 q(o1|u) + 1.65 q(o2|u).
#
# 4. Epistemic term, expected state information gain about the learning stage:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. The pilot is IG-maximal at pure s0 (0.319 vs 0.235 and
#    0.175), where its cheap outcome separates an unproven from a proven rate.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.36, 0.28), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o1 and posterior
# q0 = sigma(log A[o1,:] + log D) = (0.3025, 0.6428, 0.0547):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.427, 0.453, 0.120)  (0.401, 0.425, 0.174)  -0.455  0.380  -0.075   0.000
#   u1       (0.286, 0.376, 0.338)  (0.287, 0.376, 0.337)   0.034  0.456   0.490   0.864
#   u2       (0.347, 0.326, 0.327)  (0.330, 0.345, 0.325)  -0.076  0.466   0.390   0.136
# The policy chooses u1 at t=0 because its expected utility advantage outweighs
# u2's small information-gain lead; at pure s0, u0 is both EU-best and IG-best.
#
# Reading: pilot (u0) while s0 is believed, commit volume (u1) while s1 dominates,
# and verticalize/automate (u2) while s2 dominates. On a 21x21 simplex grid the
# EFE-optimal counts are u0=35, u1=125, u2=71 (of 231), and the IG-maximal counts
# are u0=45, u1=64, u2=122: automation is the most frequent information source
# across mixed beliefs, while the pilot is the early-stage learner. Policy
# margins are sharp at pure s0 (p(u0)=1.000) and moderate at s1/s2
# (p(u1)=0.807, p(u2)=0.775), so switching follows the inferred stage.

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

Cost-Down Learning Curve v3 - GNN representation of a16z Big Ideas 2027 idea M01 (Jess Leão, American Dynamism: "Cost down everything").
v3 remediation: idea-specific asymmetric cost readout, distinct pilot/volume/automation transition geometry, robust state-contingent policy across seeds 0-4, and verified narrative-math alignment (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical cost model or forecast.

## Signature

pending
