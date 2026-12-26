# GNN Model: Brain-Interface Translation Cycle

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Brain-Interface Translation Cycle

## ModelAnnotation

This is a compact categorical Active Inference model of the brain-interface thesis in "The brain’s breakout year": the decision maker is a neurotechnology developer choosing which modality to advance as the brain's fortress opens. Hidden states track translation maturity: s[0] fortress closed, where access is risky and noninvasive decoding is doubted, s[1] early human evidence from target engagement, chronic implants, or better AI decoding, and s[2] scaled translation with a growing wave of products and high-volume brain data. Observations are noisy readouts: o[0] an access barrier that persists for other diseases and modalities even after one opens, o[1] early human evidence that continues to stream at scale, and o[2] scaled translation that can be over-read from trial publicity or consumer demos. Each action is a distinct modality with its own mechanism and risk: u[0] delivery medicine (shuttles, chemogenetics, genetic medicines) opens the closed fortress but is disease-specific and hard to sustain at scale, u[1] invasive BCI implants convert early human evidence strongly into scaled translation while carrying surgical and reliability risk from a closed start, and u[2] noninvasive interfaces are slow from a closed start, improve with AI decoding, and sustain consumer-scale adoption best. C=(-2.4, 0.4, 2.6) ranks scaled translation above early human evidence above access barriers, D=(0.58, 0.27, 0.15) starts mostly at the closed fortress, E=(0.35, 0.43, 0.22) biases habit toward visible delivery and implant data over skeptical noninvasive interfaces, and the intended policy sequences modalities across maturity stages; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation; columns s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=delivery medicine, u[1]=invasive BCI implants, u[2]=noninvasive interfaces
C[3,type=float]         # Log-preference over o: o[2]=scaled translation best, o[1]=early human evidence next, o[0]=access barrier worst
D[3,1,type=float]       # Prior over s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation
E[3,type=float]         # Habit prior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
s[3,1,type=float]       # Current hidden-state belief: s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation
s_prime[3,1,type=float] # Next hidden-state belief over s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation
o[3,1,type=int]         # Observation: o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation
u[1,type=int]           # Chosen action index: u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
π[3,type=float]         # Policy posterior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces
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

# A: noisy translation readout P(o | s). Rows are o[0]=access barrier, o[1]=early
# human evidence, o[2]=scaled translation; columns are s[0]=fortress closed,
# s[1]=early human evidence, s[2]=scaled translation; every column sums to 1.
# Asymmetric confusions: access barrier persists at 0.44 in s1 because opening one
# modality's access does not open the brain for other diseases; early human
# evidence remains 0.32 in s2 because more implants and trials generate continuous
# new evidence; and early human evidence can be over-read at 0.28 from s0 through
# preclinical or small-study publicity.
A={
  (0.64, 0.44, 0.06),
  (0.28, 0.44, 0.32),
  (0.08, 0.12, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Slice u[0]=advance brain-delivery medicine: opens s0 toward s1 0.72 (s0 0.14,
#   s2 0.14); from s1 advances a subset to s2 0.52 while slowing (s1 0.38, s0 0.08);
#   from s2 fails to hold broad scale (s2 0.34, s1 0.54, s0 0.14) because delivery
#   is disease-specific and needs repeat dosing.
# Slice u[1]=advance invasive BCI implants: risky from s0 (s0 0.64, s1 0.26,
#   s2 0.10); from s1 converts strongly to s2 0.76 through chronic human implants
#   and high-resolution brain data; from s2 sustains only partly (s2 0.46, s1 0.32,
#   s0 0.22) under surgical and reliability risk.
# Slice u[2]=advance noninvasive interfaces: slow and skeptical from s0 (s0 0.48,
#   s1 0.42, s2 0.10); from s1 scaling laws and better AI decoding lift it to
#   s2 0.54 (s1 0.38, s0 0.08); from s2 sustains consumer adoption and silent-speech
#   scale with s2 0.52, s1 0.40, s0 0.08, leaving room for modality switching.
B={
  ( (0.14, 0.08, 0.14),
    (0.72, 0.38, 0.52),
    (0.14, 0.54, 0.34) ),
  ( (0.64, 0.04, 0.22),
    (0.26, 0.20, 0.32),
    (0.10, 0.76, 0.46) ),
  ( (0.48, 0.08, 0.08),
    (0.42, 0.38, 0.40),
    (0.10, 0.54, 0.52) )
}

# C: log-preferences over o; scaled translation is best, early human evidence next,
# access barrier worst.
C={(-2.4, 0.4, 2.6)}

# D: prior over translation stages; the fortress-closed state dominates because the
# brain has been hard to access and treat.
D={(0.58, 0.27, 0.15)}

# E: habit prior leans toward visible delivery medicine and invasive implants, the
# modalities with the most visible human data, over skeptical noninvasive interfaces.
E={(0.35, 0.43, 0.22)}

## Equations

# Generative model for the brain-interface translation cycle:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=fortress closed, s[1]=early human evidence,
# s[2]=scaled translation to o[0]=access barrier, o[1]=early human evidence,
# o[2]=scaled translation.
# B[u, s', s] = P(s' | s, u) for u[0]=delivery medicine, u[1]=invasive implants,
# u[2]=noninvasive interfaces.
# Prediction under action u: q(s') = B[u] q(s), with
# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.4 q(o0 | u) + 0.4 q(o1 | u) + 2.6 q(o2 | u), with C = (-2.4, 0.4, 2.6).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with
# E = (0.35, 0.43, 0.22) and gamma = 16.
# Mechanism reading: pragmatic value rewards opening a closed fortress and sustaining
# scaled translation; epistemic value rewards modalities whose outcome spreads
# distinguish maturity stages. Delivery medicine u0 is best from s0, invasive
# implants u1 convert early evidence s1 into scale but are risky from s0, and
# noninvasive interfaces u2 sustain s2 but are slow from a closed fortress.
# Exact t=0 and t=1 worked values for this parameterization are generated in
# evidence/worked_examples/M18.json and the manuscript table; no hand-copied
# numerics are asserted here.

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

Brain-Interface Translation Cycle v4 - situation-specific Active Inference model of a16z Big Ideas 2027 idea M18 (Zak Doric: "The brain’s breakout year").
Redesigned A/B/C/D/E with modality-specific transition mechanisms and asymmetric observation confusions.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
