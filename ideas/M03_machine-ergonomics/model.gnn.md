# GNN Model: Machine-Ergonomic Factory Retrofitter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Machine-Ergonomic Factory Retrofitter

## ModelAnnotation

A categorical Active Inference model of Will Bitsky's "Machine ergonomics" thesis in which physical manufacturing infrastructure is retrofitted for intelligent machines after the digital world was retrofitted for agents. The decision maker is a factory operations lead who must infer the plant's true machine-ergonomic readiness from noisy operational signals while choosing the next retrofit lever. Hidden states are s[0]=human-ergonomic legacy plant, s[1]=instrumented human-machine teaming plant, and s[2]=machine-ergonomic cellular plant; observations are o[0]=human-centric friction, o[1]=partial instrumentation and teaming, and o[2]=machine-ergonomic readiness. Actions are u[0]=instrument for data collection, u[1]=redesign for human-machine teaming, and u[2]=encode production logic. C={(-2.0, 0.5, 2.5)} prefers machine-ergonomic readiness over partial instrumentation and teaming over human-centric friction, while D starts mostly in the legacy plant with residual uncertainty about existing instrumentation. The adaptive policy instruments the plant when friction or uncertainty is high, redesigns into cellular human-machine teaming once instrumentation is plausible, and encodes production logic to preserve machine-ergonomic cells, returning to instrumentation if obstacles reappear. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0]=human-centric friction, o[1]=partial instrumentation/teaming, o[2]=machine-ergonomic readiness; columns s[0..2]
B[3,3,3,type=float]     # Transition P(s' | s, u): slices u[0]=instrument, u[1]=redesign teaming, u[2]=encode production logic; rows s', columns s
C[3,type=float]         # Log-preference over observations: o[0]=human-centric friction, o[1]=partial instrumentation/teaming, o[2]=machine-ergonomic readiness
D[3,1,type=float]       # Prior over hidden states: s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Predicted belief over next hidden state s'[0..2]
o[3,1,type=int]         # Observation index: o[0]=friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness
u[1,type=int]           # Chosen action index: u[0]=instrument, u[1]=redesign teaming, u[2]=encode production logic
π[3,type=float]         # Policy posterior over the three actions u[0..2]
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

# A: P(o | s); rows are observations o[0..2], columns are hidden states s[0..2].
# o[0]=human-centric friction, o[1]=partial instrumentation/teaming, o[2]=machine-ergonomic readiness.
# s[0]=human-ergonomic legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant.
# Columns sum to 1; tacit process knowledge and noisy plant signals make readiness readouts imperfect.
A={
  (0.73, 0.18, 0.06),
  (0.21, 0.63, 0.21),
  (0.06, 0.19, 0.73)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0]=instrument for data collection: moves a legacy plant toward partial
#   instrumentation and produces readiness evidence, but churns a machine-ergonomic plant.
# u[1]=redesign for human-machine teaming: premature from legacy, but converts a
#   partially instrumented plant strongly into machine-ergonomic cellular cells.
# u[2]=encode production logic: weak before instrumentation and preserves the
#   machine-ergonomic cellular state best once it exists.
B={
  ( (0.36, 0.13, 0.21),
    (0.54, 0.58, 0.47),
    (0.10, 0.29, 0.32) ),
  ( (0.69, 0.08, 0.04),
    (0.26, 0.33, 0.18),
    (0.05, 0.59, 0.78) ),
  ( (0.73, 0.16, 0.03),
    (0.20, 0.55, 0.11),
    (0.07, 0.29, 0.86) )
}

# C: log preferences that favor machine-ergonomic readiness: o[2] > o[1] > o[0].
C={(-2.0, 0.5, 2.5)}

# D: start mostly in the human-ergonomic legacy plant, with some uncertainty
# about existing partial instrumentation.
D={(0.65, 0.25, 0.10)}

# E: mild habit prior tilted toward human-machine teaming as the familiar retrofit.
E={(0.31, 0.43, 0.26)}

## Equations

# Generative model over hidden plant readiness s in {s[0]=human-ergonomic legacy plant,
# s[1]=instrumented human-machine teaming plant, s[2]=machine-ergonomic cellular plant},
# observations o in {o[0]=human-centric friction, o[1]=partial instrumentation and teaming,
# o[2]=machine-ergonomic readiness}, and actions u in {u[0]=instrument for data collection,
# u[1]=redesign for human-machine teaming, u[2]=encode production logic}.
# A[o,s] = P(o | s); B[u,s',s] = P(s' | s,u) with action slices, rows s', columns s.
#
# 1. Prediction from current belief q(s):
#      q(s' | u) = B[u] q(s) = sum_s B[u,s',s] q(s)
#      q(o | u)  = A q(s')  = sum_{s'} A[o,s'] q(s' | u)
# 2. Bayesian belief update after observing plant friction or readiness o_t:
#      q(s_t) proportional to P(o_t | s_t) * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    normalized over s_t, because readiness and embodied process knowledge are hidden.
# 3. Pragmatic value (expected utility) of action u:
#      EU(u) = sum_o q(o | u) C[o], with C[o[2]] > C[o[1]] > C[o[0]].
# 4. Epistemic value (expected state information gain) of action u:
#      IG(u) = I(S'; O | u) = sum_{s'} sum_o q(s' | u) A[o,s'] log(A[o,s'] / q(o | u)).
#    Instrumentation spreads predicted readiness states and is informative when
#    the plant's true degree of instrumentation is ambiguous.
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#      neg-EFE(u) = EU(u) + IG(u)
#    where EU(u) is the pragmatic term and IG(u) is the epistemic term.
# 6. Policy posterior and action selection with policy precision gamma = 16:
#      q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)),   u_t ~ q(pi).
# The adaptive policy instruments under friction or uncertainty, redesigns cells for
# human-machine teaming once partial instrumentation is plausible, and encodes
# production logic to preserve machine-ergonomic readiness.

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
Refined for v2 Active Inference with state-contingent instrumentation, teaming-redesign, and production-logic encoding dynamics.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
