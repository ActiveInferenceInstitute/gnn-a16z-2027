# GNN Model: Phase-Infinity Evidence Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Phase-Infinity Evidence Loop

## ModelAnnotation

A compact categorical Active Inference model of the science-services convergence in "Phase ∞: The science + services convergence". The decision maker is a healthcare product or services company leader deciding whether to stay siloed, mine real-world data, or productize the Phase ∞ bridge between science and services. Hidden state s tracks the state of the evidence loop: s[0] siloed handoff with no visibility into real-world performance, s[1] real-world signal captured from continuous health data and direct-to-patient channels, and s[2] a perpetual evidence-generation machine with research participation embedded in everyday care. Observations o are noisy readouts of evidence quality: o[0] blind handoff, o[1] real-world signal, and o[2] validated real-world evidence. Actions u are u[0] keep siloed handoff, u[1] mine real-world data, and u[2] build the Phase ∞ bridge. Because real-world performance is not directly visible from inside a product company, the leader must infer which stage of the evidence loop the company has reached; C prefers o[2] > o[1] > o[0], D starts mostly in the siloed-handoff state, and B makes data mining the route from s[0] to s[1] and bridge-building the route from s[1] to s[2], while premature bridge-building without real-world signal rarely produces validated evidence. The intended adaptive policy is to mine data first, build the bridge once real-world signal is captured, and keep feeding the loop with new signal so the evidence machine stays validated. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence; cols s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=stay siloed, u[1]=mine data, u[2]=build Phase ∞ bridge
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence machine
E[3,type=float]         # Habit prior over u[0]=stay siloed, u[1]=mine data, u[2]=build bridge
s[3,1,type=float]       # Current hidden-state belief: s[0]=siloed handoff, s[1]=real-world signal captured, s[2]=perpetual evidence machine
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence
u[1,type=int]           # Chosen action index: u[0]=keep siloed handoff, u[1]=mine real-world data, u[2]=build Phase ∞ bridge
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: noisy readout of the science-services evidence loop stage; columns are P(o | s) and sum to 1.
# Columns: s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence. Rows: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated evidence.
A={
  (0.86, 0.14, 0.04),
  (0.11, 0.72, 0.15),
  (0.03, 0.14, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Action u[0] = keep siloed handoff: visibility is lost and the loop decays back toward s[0].
# Action u[1] = mine real-world data: moves s[0] to s[1] and sustains the loop with fresh signal.
# Action u[2] = build the Phase ∞ bridge: moves s[1] strongly to s[2], but premature bridge-building from s[0] lacks validated endpoints.
B={
  ( (0.85, 0.40, 0.20),
    (0.12, 0.48, 0.45),
    (0.03, 0.12, 0.35) ),
  ( (0.25, 0.12, 0.06),
    (0.62, 0.50, 0.42),
    (0.13, 0.38, 0.52) ),
  ( (0.55, 0.11, 0.07),
    (0.33, 0.25, 0.35),
    (0.12, 0.64, 0.58) )
}

# C: log preferences that favor validated real-world evidence: o[0] < o[1] < o[2].
C={(-1.7, 0.3, 1.8)}

# D: starts mostly in the siloed-handoff state described as today's default.
D={(0.55, 0.30, 0.15)}

# E: habit leans toward the familiar siloed product handoff.
E={(0.44, 0.32, 0.24)}

## Equations

# Generative model for the Phase-Infinity evidence loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=siloed, s[1]=signal captured, s[2]=perpetual evidence to o[0..2];
# B[u, s', s] = P(s' | s, u) encodes how u[0]=stay siloed, u[1]=mine data, u[2]=build bridge move around the loop.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 convention);
# policy posterior q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# The pragmatic term rewards movement toward validated real-world evidence; the epistemic term rewards data-mining
# steps that resolve whether real-world signal can actually support validated endpoints.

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
gamma: 16.0

## Footer

Phase-Infinity Evidence Loop v2 - v2 Active Inference refinement of a16z Big Ideas 2027 idea M16 (Julie Yoo: "Phase ∞: The science + services convergence").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
