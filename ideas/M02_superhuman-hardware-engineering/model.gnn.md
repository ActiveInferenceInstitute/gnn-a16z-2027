# GNN Model: Atoms-in-the-Loop Hardware Studio

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Atoms-in-the-Loop Hardware Studio

## ModelAnnotation

A hardware studio engineering lead chooses where to invest the next iteration of the design-build-test-iterate loop: better simulation and world models (u0), a physical test pipeline that reads measurements back from atoms (u1), or codified process knowledge and manufacturing capacity (u2). The hidden state s is how tightly the loop is closed: s0 design decoupled from atoms with slow or absent physical feedback, s1 a partially closed loop where simulation and first builds return evidence, s2 a tight atoms-in-the-loop cycle that is fast and repeatable at scale. Observations o are noisy readouts of loop feedback - o0 lossy physical feedback, o1 partial loop closure, o2 tight physical feedback - and the true closure of the loop is never observed, so the lead must infer whether measurement data is actually flowing before paying for capacity. C prefers o2 to o1 to o0, so pragmatic value rewards a loop that is genuinely closed, while expected information gain rewards actions whose outcome discriminates partial from tight closure. B encodes the essay's asymmetry: from s0 simulation is the only cheap lever and it carries the studio into partial closure, whereas building test pipelines or codifying knowledge before there is instrumentation mostly burns budget in place; from s1 the test pipeline is what closes the loop, and at s2 codified process knowledge and supply capacity are what keep it tight. Over-relying on simulation once physical data exists is explicitly penalized, because pure digital iteration drifts away from the atoms. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical model of hardware engineering productivity.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop
s_prime[3,1,type=float] # Predicted next-state belief over the same three loop states
o[3,1,type=int]         # Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback
u[1,type=int]           # Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify process knowledge and supply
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

# A: noisy readout of how tightly the physical loop is closed; rows are
# observations, columns are hidden states, and every column sums to 1.
# Rows: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight feedback.
# Columns: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight cycle.
A={
  (0.78, 0.11, 0.11),
  (0.11, 0.78, 0.11),
  (0.11, 0.11, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action u[0] = improve simulation and world models: cheap and effective while the
#   loop is decoupled, but once measurements exist, simulation-only iteration
#   drifts back toward decoupled design.
# Action u[1] = build physical test pipeline: premature without instrumentation,
#   and the action that closes the loop once partial feedback exists.
# Action u[2] = codify process knowledge and supply capacity: premature before any
#   data and pipeline exist, but what keeps a tight loop tight and scalable.
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.30, 0.28, 0.20),
    (0.66, 0.20, 0.48),
    (0.04, 0.52, 0.32) ),
  ( (0.84, 0.05, 0.12),
    (0.14, 0.40, 0.34),
    (0.02, 0.55, 0.54) ),
  ( (0.87, 0.17, 0.03),
    (0.11, 0.45, 0.22),
    (0.02, 0.38, 0.75) )
}

# C: log preferences over observations, ordered o[0] < o[1] < o[2]:
# lossy physical feedback is least preferred, a tight loop most preferred.
C={(-1.20, 0.10, 1.10)}

# D: start mostly decoupled from atoms, because frontier design tools are already
# strong while physical feedback remains the lossy bottleneck.
D={(0.68, 0.25, 0.07)}

# E: habit prior tilted toward simulation, the studio's familiar cheap lever.
E={(0.38, 0.34, 0.28)}

## Equations

# Generative model over the hardware studio loop:
#   s_t in {s0 decoupled from atoms, s1 partially closed loop, s2 tight cycle}
#   o_t in {o0 lossy feedback, o1 partial closure, o2 tight physical feedback}
#   u_t in {u0 simulation, u1 physical test pipeline, u2 codify knowledge/supply}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
#
# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
#    A physical measurement that arrives faster than expected raises belief on s2
#    and redirects investment from simulation toward codification.
#
# 3. Pragmatic term, expected utility of a tighter loop:
#    EU(u) = sum_o q(o | u) C[o] = -1.20 q(o0|u) + 0.10 q(o1|u) + 1.10 q(o2|u).
#
# 4. Epistemic term, expected state information gain about loop closure:
#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
#    Simulating while the loop is decoupled is informative because the outcome
#    separates a studio that can close the loop digitally from one that cannot.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16
#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).
#
# Reading: simulate while s0 is believed, invest in the physical test pipeline once
# partial closure is believed, and codify process knowledge / supply capacity once
# the loop is tight; the tight stage keeps a soft policy because testing and
# codification remain close in expected free energy.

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

Atoms-in-the-Loop Hardware Studio v2 - GNN representation of a16z Big Ideas 2027 idea M02 (Christian Keil, American Dynamism: "Superhuman hardware engineering").
v2 Active Inference refinement: state-contingent simulate/test/codify policy with an
explicit expected-utility plus expected-information-gain decomposition (gamma = 16).
Illustrative 3x3x3 categorical POMDP; not an empirical model of hardware productivity.

## Signature

pending
