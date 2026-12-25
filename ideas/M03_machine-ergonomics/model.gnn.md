# GNN Model: Machine-Ergonomic Factory Retrofitter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Machine-Ergonomic Factory Retrofitter

## ModelAnnotation

A factory operations lead chooses which retrofit lever to apply next: instrumenting the plant for machine-readable data collection (u0), redesigning layouts and tools into human-machine teaming cells (u1), or encoding production logic into the factory for model training and fleet management (u2). The hidden state is the plant's machine-ergonomic readiness: s0 a human-ergonomic legacy plant, s1 an instrumented plant whose cells and technician workflows are being rebuilt for teaming, and s2 a cellular, composable machine-ergonomic plant. Observations are noisy plant readouts - human-centric friction (o0), partial instrumentation and teaming (o1), or machine-ergonomic readiness (o2) - and sensor coverage can look good while process knowledge stays tacit, so readiness must be inferred. C = (-1.70, 0.12, 1.45) ranks o2 above o1 above o0, while B encodes the sequencing argument: instrumentation is what first makes a legacy plant legible (s0 to s1 0.52), teaming redesign is what turns an instrumented plant into a cellular machine-ergonomic one (s1 to s2 0.62), and encoded production logic holds readiness once cells exist (0.70 self-loop at s2); redesign at s2 carries real risk of disturbing working cells (slips to s1 0.44), and encoding or redesign before instrumentation mostly leaves the legacy plant unchanged. D = (0.72, 0.20, 0.08) starts mostly in the human-ergonomic legacy state because existing factories and tools were built around human operators, and E = (0.34, 0.40, 0.26) mildly favors the human-machine teaming story. The intended policy is a minimal horizon-1 Active Inference policy that instruments while the plant looks legacy, redesigns cells once instrumentation is believed, and encodes production logic once cellular teaming is believed. This is an illustrative 3x3x3 categorical POMDP formalizing the retrofit decision structure of the essay, not an empirical factory model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant
s_prime[3,1,type=float] # Predicted next-state belief over the same three readiness stages
o[3,1,type=int]         # Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness
u[1,type=int]           # Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic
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
# s[0..2], and every column sums to 1. Readiness readouts are asymmetric: s0
# shows human-centric friction 0.80 with o1 leakage 0.18; s1 (instrumented and
# teaming) reads o1 0.64 with 0.18 leakage to both o0 and o2, because sensors can
# be installed while process knowledge stays tacit; s2 reads readiness 0.76 with
# a 0.16 leak to partial teaming.
# Rows: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=readiness.
# Columns: s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant.
A={
  (0.80, 0.18, 0.08),
  (0.16, 0.64, 0.16),
  (0.04, 0.18, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = instrument for data collection: from s0 moves to s1 with 0.52
#   (stays s0 0.40, s2 0.08); from s1 it accumulates data but without redesign
#   stays s1 0.58 (s2 0.28, s0 0.14); at s2 it reworks sensor placement and can
#   disturb working cells (s2 0.42, s1 0.48, s0 0.10).
# Action u[1] = redesign for human-machine teaming: premature from s0 (stays
#   s0 0.80); from s1 it turns instrumentation into cellular teaming (s2 0.62,
#   s1 0.30, s0 0.08); at s2 it risks disturbing working cells (s2 0.44, s1 0.44, s0 0.12).
# Action u[2] = encode production logic: premature from s0 (stays s0 0.84);
#   from s1 it converts gradually (s2 0.32, s1 0.56, s0 0.12); at s2 it holds
#   readiness with 0.70 (s1 0.24, s0 0.06).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.40, 0.14, 0.10),
    (0.52, 0.58, 0.48),
    (0.08, 0.28, 0.42) ),
  ( (0.80, 0.08, 0.12),
    (0.15, 0.30, 0.44),
    (0.05, 0.62, 0.44) ),
  ( (0.84, 0.12, 0.06),
    (0.12, 0.56, 0.24),
    (0.04, 0.32, 0.70) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# human-centric friction is least preferred, machine-ergonomic readiness most.
C={(-1.70, 0.12, 1.45)}

# D: existing factories and tools were built for human operators, so the plant
# starts mostly legacy with meaningful chance instrumentation has begun.
D={(0.72, 0.20, 0.08)}

# E: habit prior tilted toward the human-machine teaming retrofit story.
E={(0.34, 0.40, 0.26)}

## Equations

# Generative model over the factory retrofit:
#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}
#   o_t in {o0 human-centric friction, o1 partial instrumentation, o2 machine-ergonomic readiness}
#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] gives
#    P(o | s') and every column of A sums to 1.
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    A technician-productivity readout that still looks human-centric pulls belief
#    back toward s0 and delays redesign and encoding.
#
# 3. Pragmatic term, expected utility of machine-ergonomic readiness, with C substituted:
#    EU(u) = sum_o q(o | u) C[o] = -1.70 q(o0|u) + 0.12 q(o1|u) + 1.45 q(o2|u).
#
# 4. Epistemic term, expected state information gain about plant readiness:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),
#    with 0 log 0 = 0. Teaming redesign is the most frequent IG-maximal action
#    (142 of 231 simplex points) because its outcome separates a merely wired
#    plant from one whose cells and process knowledge actually changed.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16
#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.34, 0.40, 0.26), u_t ~ q(pi).
#
# Worked t=0 check at the seed-0 first observation o0 and posterior
# q0 = sigma(log A[o0,:] + log D) = (0.9314, 0.0582, 0.0103):
#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)
#   u0       (0.382, 0.523, 0.095)  (0.407, 0.411, 0.182)  -0.379  0.273  -0.107   1.000
#   u1       (0.751, 0.162, 0.087)  (0.637, 0.238, 0.125)  -0.872  0.231  -0.642   0.000
#   u2       (0.790, 0.147, 0.063)  (0.663, 0.230, 0.106)  -0.947  0.197  -0.750   0.000
# The policy chooses instrumentation u0 at t=0 because it is both EU-best and
# IG-best from the legacy corner.
#
# Reading: instrument (u0) while s0 is believed, redesign for teaming (u1) while
# s1 dominates, and encode production logic (u2) while s2 dominates. On a 21x21
# simplex grid the EFE-optimal counts are u0=82, u1=83, u2=66 (of 231), and the
# IG-maximal counts are u0=16, u1=142, u2=73. Pure-state margins are sharp:
# p(u0|s0)=1.000, p(u1|s1)=0.994, p(u2|s2)=0.956; at pure s2 teaming redesign
# still has the highest raw IG (0.281) but encoded logic wins on EU (0.620 vs 0.294).

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16

## Footer

Machine-Ergonomic Factory Retrofitter v3 - GNN representation of a16z Big Ideas 2027 idea M03 (Will Bitsky, American Dynamism: "Machine ergonomics").
v3 remediation: distinct instrument/teaming/encode transition geometry, asymmetric plant-readiness noise, seeds 0-4 robust state-contingent policy, and verified narrative-math alignment (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical factory model.

## Signature

pending
