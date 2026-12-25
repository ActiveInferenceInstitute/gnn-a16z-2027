# GNN Model: Brain-Interface Translation Cycle

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Brain-Interface Translation Cycle

## ModelAnnotation

This is a compact categorical Active Inference model of the brain-interface thesis in "The brain’s breakout year". The decision maker is a neurotechnology company or brain-interface developer choosing which modality to advance, and the hidden state s is the stage of the brain translation cycle: s[0] fortress closed, where access is risky and noninvasive decoding is doubted, s[1] early human evidence from target engagement, chronic implants in human studies, or better AI decoding, and s[2] scaled translation where a growing wave of products and high-volume brain data unlock discoveries and restored function. Observations o are noisy progress readouts: o[0] an access barrier, o[1] early human evidence, and o[2] scaled translation. Actions u are u[0] advance brain-delivery medicine, u[1] advance invasive BCI implants, and u[2] advance noninvasive interfaces; C prefers scaled translation over early human evidence over access barriers, and D starts mostly at the closed fortress. B is state-contingent: delivery medicine opens s[0] toward s[1] but cannot hold scaled translation, invasive implants convert early human evidence strongly to s[2] but are risky from a closed start and only partly sustain scaling, and noninvasive interfaces are slower from a closed start, competitive from s[1], and sustain s[2] through consumer adoption and better AI decoding. Because translation maturity is never directly observed, the developer must infer it from access, evidence, and adoption signals and change modality as the belief shifts. The intended adaptive policy advances delivery medicine while the fortress is closed, shifts to invasive implants once human evidence appears, then scales through noninvasive interfaces while returning to earlier modalities when the cycle decays; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # P(o | s); rows o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation; columns s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state; slices u[0]=brain-delivery medicine, u[1]=invasive BCI implants, u[2]=noninvasive interfaces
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

# A: noisy translation readout P(o | s); rows are o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation;
# columns are s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation; every column sums to 1.
A={
  (0.88, 0.10, 0.02),
  (0.09, 0.66, 0.18),
  (0.03, 0.24, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each slice, rows are next
# states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Slice u[0]=advance brain-delivery medicine: opens s0 toward s1 (next s1=0.74), advances some s1
# toward s2 (0.56, s1 0.48), but cannot hold scaled s2 (next s0=0.22, s1=0.56, s2=0.22).
# Slice u[1]=advance invasive BCI implants: risky from s0 (next s0=0.68), converts s1 strongly to s2
# (0.78), and only partly sustains s2 (next s2=0.48, s1=0.40).
# Slice u[2]=advance noninvasive interfaces: slower from s0 (next s1=0.46); competitive at s1
# (next s2=0.48, s1=0.42); sustains s2 through adoption and decoding (next s2=0.64, s1=0.30).
B={
  ( (0.16, 0.08, 0.22),
    (0.74, 0.48, 0.56),
    (0.10, 0.44, 0.22) ),
  ( (0.68, 0.04, 0.12),
    (0.26, 0.18, 0.40),
    (0.06, 0.78, 0.48) ),
  ( (0.46, 0.10, 0.06),
    (0.46, 0.42, 0.30),
    (0.08, 0.48, 0.64) )
}

# C: log-preferences over o; scaled translation is best, early human evidence next, access barrier worst.
C={(-2.0, 0.50, 2.2)}

# D: prior over translation stages; the fortress-closed state dominates because the brain has been hard to access.
D={(0.64, 0.22, 0.14)}

# E: habit prior leans toward delivery medicine and invasive implants, the modalities with the most visible human data.
E={(0.37, 0.35, 0.28)}

## Equations

# Generative model for the brain-interface translation cycle:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) maps s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation to
# o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation.
# B[u, s', s] = P(s' | s, u) for u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces.
# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);
# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').
# Bayesian belief update after observing o_t:
# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),
# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).
# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]
# = -2.0 q(o0 | u) + 0.50 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.0, 0.50, 2.2).
# Epistemic term (expected state information gain): IG(u) = I(S'; O)
# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.37, 0.35, 0.28) and gamma = 16.
# Pragmatic work: delivery medicine u0 is best at pure s0 (EU 0.404, policy 1.0); invasive implants u1
# are best at pure s1 (EU 1.464); noninvasive interfaces u2 are best at pure s2 (EU 1.257). At D policy
# mass is 0.966 on u0, opening the fortress before later modality shifts.
# Epistemic work: invasive implants u1 are IG-maximal over most of the simplex (167/231 grid points;
# mean IG 0.422 vs 0.394 for u2 and 0.330 for u0) because their transition straddles early-evidence and
# scaled readouts; at pure s0, noninvasive decoding u2 has the largest immediate IG (0.406 vs 0.354 for
# u1 and 0.269 for u0) yet lower EU, and at pure s2 delivery u0 has the largest IG (0.381) despite
# lower EU, so the policy is mostly pragmatic with a clear epistemic contribution at s0.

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

Brain-Interface Translation Cycle v3 - remediated Active Inference model of a16z Big Ideas 2027 idea M18 (Zak Doric: "The brain’s breakout year").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
