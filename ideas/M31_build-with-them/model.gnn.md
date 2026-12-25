# GNN Model: Design-Partner Discovery Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Design-Partner Discovery Loop

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the design-partner-first playbook in "Build with them, not for them", where a pre-seed or seed founder chooses the next cycle of the discovery loop. Hidden state s is the product's evidence position: speculative whiteboard build (s0), partner-shaped learning with a committed design partner (s1), or validated pull with paid contracts and expansion (s2); observations o are noisy readouts of thin or no sign-up (o0), partner engagement with real documents and fast fixes (o1), and paid pull and expansion (o2). Actions u are whiteboard building (u0, an illustrative dominated foil), co-building with a design partner (u1), and testing paid pull against agreed success metrics (u2). C=(-2.4, 0.3, 2.1) orders o0 < o1 < o2, while D=(0.68, 0.22, 0.10) starts near speculative build with meaningful uncertainty because no committed partner or real workflow evidence exists yet. Because the evidence position is observed only through noisy partner and prospect signals, the founder must infer it: co-building has the highest mean information gain over the belief simplex and is chosen under early uncertainty, paid-pull testing converts inferred partner engagement into validated pull, and co-building sustains validated pull when paid-pull pressure would erode it. The seed-0 run stays between u1 and u2 (7 and 5 choices; max share 0.583) as partner and prospect readouts move belief between speculative/validated and partner-shaped states, while whiteboard building (u0) is EFE-dominated over the belief simplex and appears only as the old-playbook foil. This is an illustrative model, not an empirical forecast of startup or product-discovery outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=speculative whiteboard build, s[1]=partner-shaped learning, s[2]=validated pull
# Observations o: o[0]=thin or no sign-up, o[1]=partner engagement with real documents and fast fixes, o[2]=paid pull and expansion
# Actions u: u[0]=build from the whiteboard (illustrative foil), u[1]=co-build with a design partner, u[2]=test paid pull
A[3,3,type=float]      # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]    # Transition tensor B[u, s', s]: action u[0..2], next state s'[0..2], previous state s[0..2]
C[3,type=float]        # Log-preference vector over observations o[0..2]
D[3,1,type=float]      # Prior over initial hidden states s[0..2]
E[3,type=float]        # Habit prior over actions u[0..2]
s[3,1,type=float]      # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s[0..2]
o[3,1,type=int]        # Observation index over o[0..2]
u[1,type=int]          # Chosen action index over u[0..2]
π[3,type=float]        # Policy over the three actions u[0..2]
G[π,type=float]        # Expected free energy per policy
t[1,type=int]          # Discrete time step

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

# A: noisy readout of the evidence position. Columns are hidden states s0/s1/s2 and sum to 1;
# speculative build produces mostly thin sign-up (0.66) but some polite partner interest (0.26);
# partner-shaped learning produces engagement (0.71) with some paid-pull noise (0.15);
# validated pull produces paid expansion (0.72) with occasional engagement (0.23).
A={
  (0.66, 0.14, 0.05),
  (0.26, 0.71, 0.23),
  (0.08, 0.15, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice, rows are
# next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# Action 0 = build from the whiteboard: keeps speculative build near s0 (0.78) and pulls
# partner-shaped or validated states back toward speculative build (0.51 / 0.41 to s0).
# Action 1 = co-build with a design partner: a spread, probe-like transition that moves s0
# toward s1 (0.46) while keeping some mass in every state, renews s1 from s2 (0.47), and
# sustains validated pull (0.41 in s2); its mixed columns make it the highest-mean-IG action.
# Action 2 = test paid pull: stalls from speculative build (0.72 back to s0), converts
# partner-shaped learning into validated pull (0.76 to s2), and over-pressures validated
# pull back into partner-shaped learning (0.71 to s1).
B={
  ( (0.78, 0.51, 0.41),
    (0.13, 0.35, 0.39),
    (0.09, 0.14, 0.20) ),
  ( (0.33, 0.22, 0.12),
    (0.46, 0.48, 0.47),
    (0.21, 0.30, 0.41) ),
  ( (0.72, 0.01, 0.04),
    (0.19, 0.23, 0.71),
    (0.09, 0.76, 0.25) )
}

# C: log preferences that favor validated pull: o0 < o1 < o2.
C={(-2.4, 0.3, 2.1)}

# D: start skeptical, near the speculative-build state, with meaningful uncertainty.
D={(0.68, 0.22, 0.10)}

# E: habit prior tilted toward the old build-first playbook.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model for the Design-Partner Discovery Loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=speculative whiteboard build, s1=partner-shaped learning, s2=validated pull},
# o in {o0=thin or no sign-up, o1=partner engagement, o2=paid pull and expansion},
# u in {u0=build from whiteboard, u1=co-build with design partner, u2=test paid pull}.
# A[o, s] = P(o | s) is the noisy readout of the evidence position; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.4 q(o0 | u) + 0.3 q(o1 | u) + 2.1 q(o2 | u), with C = (-2.4, 0.3, 2.1).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.45, 0.35, 0.20).
# Worked one-step values at the initial prior D = (0.68, 0.22, 0.10):
#    u0: EU=-0.712, IG=0.206, neg-EFE=-0.506, q(pi)=0.000
#    u1: EU= 0.073, IG=0.273, neg-EFE= 0.346, q(pi)=0.995
#    u2: EU=-0.245, IG=0.291, neg-EFE= 0.046, q(pi)=0.005
# The pragmatic term rewards movement toward o2 (paid pull) and away from o0; the epistemic
# term rewards spread across states that the likelihood distinguishes. Over the 21x21 belief
# simplex u1 is IG-optimal in 112/231 grid beliefs (highest mean IG 0.270) and u2 in 91/231;
# u2 is slightly more informative than u1 at the skeptical prior D (0.291 vs 0.273) because it
# sharply separates stalled, converted, and eroded states, but u1's higher EU wins at D.
# u0 is never EFE-optimal anywhere on the belief simplex (0/231); it is a deliberate foil.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (co-build);
# at high belief in s1 it selects u2 (test paid pull). On seed 0 the rollout is [1,1,2,2,1,1,1,2,1,2,2,1]
# (counts [0,7,5], max share 0.583), switching as observations revise belief rather than by fixed cycling.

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

Design-Partner Discovery Loop v3 - GNN representation of a16z Big Ideas 2027 idea M31 (Marcus Segal: "Build with them, not for them").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
