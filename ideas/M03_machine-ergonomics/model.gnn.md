# GNN Model: Machine-Ergonomic Factory Retrofitter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Machine-Ergonomic Factory Retrofitter

## ModelAnnotation

A factory operations lead chooses which retrofit lever to apply next: instrument the plant for machine-readable data collection (u0), redesign layouts and tools into human-machine teaming cells (u1), or encode production logic into the factory for model training and fleet management (u2). The hidden state s is the plant's machine-ergonomic readiness: s0 a human-ergonomic legacy plant, s1 an instrumented plant whose cells and technician workflows are being rebuilt for teaming, s2 a machine-ergonomic cellular plant. Observations o are noisy readiness readouts - o0 human-centric friction, o1 partial instrumentation and teaming, o2 machine-ergonomic readiness - so the lead must infer how much of the retrofit has actually landed before funding the next phase. C prefers o2 to o1 to o0, so pragmatic value rewards a plant that machines can actually work in, while expected information gain rewards instrumentation while the plant's data readiness is still uncertain. B encodes the sequencing argument of the essay: from s0 instrumentation is the lever that makes the plant legible, whereas redesigning cells or encoding production logic before data exists mostly leaves the plant as it was; teaming redesign is what carries an instrumented plant into a cellular machine-ergonomic state, and encoded production logic is what holds that state while fleet and training infrastructure mature. At s2 redesign still carries meaningful risk of disturbing working cells, so the mature policy keeps sampling it alongside teaming and instrumentation. This is an illustrative 3x3x3 categorical POMDP formalizing the retrofit decision structure of the essay, not an empirical factory model.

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

# A: noisy readout of the plant's machine-ergonomic readiness; rows are
# observations, columns are hidden states, and every column sums to 1.
# Rows: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=readiness.
# Columns: s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant.
A={
  (0.76, 0.12, 0.12),
  (0.12, 0.76, 0.12),
  (0.12, 0.12, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = instrument for data collection: the first lever that can move a
#   legacy plant, but low-value once data pipelines already exist.
# Action u[1] = redesign for human-machine teaming: premature in a legacy plant,
#   and the action that turns instrumentation into cellular machine ergonomics.
# Action u[2] = encode production logic: premature before data and teaming exist,
#   and what holds a machine-ergonomic plant while fleet tooling matures.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.34, 0.27, 0.19),
    (0.63, 0.20, 0.46),
    (0.03, 0.53, 0.35) ),
  ( (0.85, 0.05, 0.11),
    (0.13, 0.42, 0.36),
    (0.02, 0.53, 0.53) ),
  ( (0.88, 0.14, 0.03),
    (0.10, 0.48, 0.19),
    (0.02, 0.38, 0.78) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# human-centric friction is least preferred, machine-ergonomic readiness most.
C={(-1.20, 0.08, 1.08)}

# D: start mostly in the human-ergonomic legacy plant, because existing factories
# and tools were built around human operators rather than production logic.
D={(0.75, 0.19, 0.06)}

# E: habit prior tilted toward human-machine teaming, the familiar retrofit story.
E={(0.34, 0.40, 0.26)}

## Equations

# Generative model over the factory retrofit:
#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}
#   o_t in {o0 human-centric friction, o1 partial instrumentation, o2 machine-ergonomic readiness}
#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
#    A technician-productivity readout that still looks human-centric pulls belief
#    back toward s0 and delays the redesign and encoding phases.
#
# 3. Pragmatic term, expected utility of machine-ergonomic readiness:
#    EU(u) = sum_o q(o | u) C[o] = -1.20 q(o0|u) + 0.08 q(o1|u) + 1.08 q(o2|u).
#
# 4. Epistemic term, expected state information gain about plant readiness:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    Instrumentation is informative in a legacy plant because its outcome reveals how
#    much of the process is already machine-readable.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).
#
# Reading: instrument while the plant looks legacy, redesign cells once data exists,
# encode production logic once cells are cellular and teaming is established; at the
# machine-ergonomic stage teaming redesign and encoding stay within a small margin,
# so the retrofit policy keeps both levers in play.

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

Machine-Ergonomic Factory Retrofitter v2 - GNN representation of a16z Big Ideas 2027 idea M03 (Will Bitsky, American Dynamism: "Machine ergonomics").
v2 Active Inference refinement: state-contingent instrument/redesign/encode policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical factory model.

## Signature

pending
