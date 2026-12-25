# GNN Model: Brain-Interface Translation Cycle

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Brain-Interface Translation Cycle

## ModelAnnotation

A compact categorical Active Inference model of the brain-interface thesis in "The brain’s breakout year". The decision maker is a neurotechnology company or brain-interface developer choosing which modality to advance, and the hidden state s is the stage of the brain translation cycle: s[0] fortress closed, where access is risky and noninvasive decoding is doubted, s[1] early human evidence, from target engagement, chronic implants in human studies, or better AI decoding, and s[2] scaled translation, where a growing wave of products and high-volume brain data unlock discoveries and restored function. Observations o are noisy progress readouts: o[0] an access barrier, o[1] early human evidence, and o[2] scaled translation. Actions u are u[0] advance brain-delivery medicine, u[1] advance invasive BCI implants, and u[2] advance noninvasive interfaces. C prefers scaled translation (o[2] > o[1] > o[0]), D starts mostly at the closed fortress, and B is state-contingent: delivery medicine opens the fortress but cannot hold it alone, invasive implants convert early human evidence into high-resolution scaled data but are risky from a closed start, and noninvasive interfaces are what sustain scaled translation through consumer adoption and better AI decoding. Because translation maturity is never directly observed, the developer must infer it from access, evidence, and adoption signals and change modality as the belief shifts. The intended adaptive policy advances delivery medicine while the fortress is closed, shifts to invasive implants once human evidence appears, then scales through noninvasive interfaces while returning to delivery and implant work when the cycle decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation; columns s[0]=fortress closed, s[1]=early evidence, s[2]=scaled translation
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
C[3,type=float]         # Log-preference over o: o[2] best, o[1] next, o[0] worst
D[3,1,type=float]       # Prior over s[0]=fortress closed, s[1]=early evidence, s[2]=scaled translation
E[3,type=float]         # Habit prior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
s[3,1,type=float]       # Current hidden-state belief: s[0]=fortress closed, s[1]=early evidence, s[2]=scaled translation
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]         # Observation: o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation
u[1,type=int]           # Chosen action index: u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
π[3,type=float]         # Policy posterior over u[0..2]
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

# A: noisy translation readout P(o | s); rows are o[0..2] and columns are s[0..2]; every column sums to 1.
A={
  (0.84, 0.12, 0.04),
  (0.11, 0.78, 0.11),
  (0.05, 0.10, 0.85)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=advance brain-delivery medicine: opens s[0] toward s[1] but cannot hold scaled translation.
# Slice u[1]=advance invasive BCI implants: risky from s[0], converts s[1] strongly into s[2],
# and only partly sustains s[2] through high-resolution data.
# Slice u[2]=advance noninvasive interfaces: slower from s[0], competitive from s[1], and the modality
# that sustains s[2] through consumer adoption and better AI decoding.
B={
  ( (0.25, 0.10, 0.20),
    (0.70, 0.35, 0.55),
    (0.05, 0.55, 0.25) ),
  ( (0.65, 0.05, 0.15),
    (0.30, 0.25, 0.50),
    (0.05, 0.70, 0.35) ),
  ( (0.50, 0.05, 0.05),
    (0.45, 0.45, 0.25),
    (0.05, 0.50, 0.70) )
}

# C: log-preferences; scaled translation ranks o[2] > o[1] early human evidence > o[0] access barrier.
C={(-1.4, 0.5, 1.6)}

# D: prior over translation stages; the fortress-closed state dominates because the brain has been hard to access.
D={(0.55, 0.30, 0.15)}

# E: habit prior leans toward delivery medicine and invasive implants, the modalities with the most visible human data.
E={(0.38, 0.34, 0.28)}

## Equations

# Generative model for the brain-interface translation cycle:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=fortress closed, s[1]=early evidence, s[2]=scaled translation to
# o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation.
# B[u, s', s] = P(s' | s, u) for u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces.
# Prediction: q(s') = B[u] q(s); predictive observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t: q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o] = sum_o [A B[u] q(s)]_o C[o].
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log(A[o,s'] / q(o | u)).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u)  (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.
# Pragmatic work: a modality is preferred when it is likely to yield early human evidence (o[1]) or
# scaled translation (o[2]) rather than another access barrier (o[0]).
# Epistemic work: delivery medicine and implants are preferred when their human readouts most sharply
# separate a closed fortress from genuine target engagement, so scaling is not attempted blind.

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

Brain-Interface Translation Cycle v2 - Active Inference refinement of a16z Big Ideas 2027 idea M18 (Zak Doric: "The brain’s breakout year").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
