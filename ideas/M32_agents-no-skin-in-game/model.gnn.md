# GNN Model: Accountable-Cofounder Escalation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Accountable-Cofounder Escalation

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the accountability argument in "Your agents don’t have skin in the game", where a solo founder chooses how to pressure-test an assumption or avoidant decision that agents can execute but do not share consequences for. Hidden state s tracks the accountability status of the decision: an unchecked assumption or avoidance pattern (s0), an accountable challenge engaged by a trusted human counterpart (s1), or a shared-consequence commitment with real stakes (s2); observations o are noisy readouts of stake-free agreement or avoidance (o0), a trusted objection raised (o1), and a shared decision with stakes (o2). Actions u are asking the agent (u0, an illustrative dominated foil), consulting an accountable counterpart such as an involved investor, founder peer, or early equity-holding hire (u1), and binding that counterpart into the outcome through meaningful equity or shared commitments (u2). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, while D=(0.72, 0.19, 0.09) starts mostly on the unchecked-assumption state with meaningful uncertainty because execution agents are the default and no accountable counterpart has yet been engaged. Because accountability status is not directly observed and agent agreement is easy to mistake for judgment, the founder must infer it: consulting a counterpart has the highest mean information gain and is selected under early uncertainty, binding converts an inferred accountable challenge into shared-consequence commitment, and consulting again sustains commitment when repeated binding would erode it. Across the seed-0 horizon the founder alternates between u1 and u2 (6 and 4 choices; max share 0.600) as noisy agent and counterpart signals revise accountability belief, whereas asking the agent (u0) never wins EFE over the belief simplex and serves only as the stake-free foil. This is an illustrative model, not an empirical forecast or evidence that cofounders outperform solo founders.

## StateSpaceBlock

# Hidden states s: s[0]=unchecked assumption or avoidance, s[1]=accountable challenge engaged, s[2]=shared-consequence commitment
# Observations o: o[0]=stake-free agreement or avoidance, o[1]=trusted objection raised, o[2]=shared decision with stakes
# Actions u: u[0]=ask the agent (illustrative foil), u[1]=consult an accountable counterpart, u[2]=bind a counterpart into the outcome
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

# A: noisy readout of accountability status. Columns s0/s1/s2 sum to 1; stake-free
# agreement or avoidance dominates s0 (0.60) but can be confused with objection noise (0.30);
# trusted objections dominate s1 (0.62) with some shared-decision leakage (0.16);
# shared decisions dominate s2 (0.70) with some objection noise (0.25).
A={
  (0.60, 0.22, 0.05),
  (0.30, 0.62, 0.25),
  (0.10, 0.16, 0.70)
}

# B: stored as (action, next_state, previous_state). Rows are next states s'[0..2],
# columns are previous states s[0..2]; every column sums to 1.
# Action 0 = ask the agent: keeps unchecked assumptions in s0 (0.83) and erodes
# challenge/commitment back toward s0 (0.45 and 0.39).
# Action 1 = consult an accountable counterpart: spread, probe-like columns that surface
# challenge from s0 (0.53 to s1) and deepen or sustain s1/s2 (0.41/0.41 from s1; 0.61 s2
# and 0.36 s1 from s2); its mixed columns make it the highest-mean-IG action.
# Action 2 = bind a counterpart into the outcome: stalls from s0 (0.60 back to s0), converts
# accountable challenge into shared commitment (0.79 to s2), and repeated binding erodes
# commitment back into challenge (0.71 to s1).
B={
  ( (0.83, 0.45, 0.39),
    (0.11, 0.41, 0.37),
    (0.06, 0.14, 0.24) ),
  ( (0.25, 0.18, 0.03),
    (0.53, 0.41, 0.36),
    (0.22, 0.41, 0.61) ),
  ( (0.60, 0.01, 0.01),
    (0.25, 0.20, 0.71),
    (0.15, 0.79, 0.28) )
}

# C: log preferences that favor shared-consequence commitment: o0 < o1 < o2.
C={(-2.6, 0.4, 2.2)}

# D: start with most mass on the unchecked-assumption state, with meaningful uncertainty.
D={(0.72, 0.19, 0.09)}

# E: habit prior tilted toward asking agents first.
E={(0.55, 0.30, 0.15)}

## Equations

# Generative model for Accountable-Cofounder Escalation:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=unchecked assumption, s1=accountable challenge engaged, s2=shared-consequence commitment},
# o in {o0=stake-free agreement or avoidance, o1=trusted objection raised, o2=shared decision with stakes},
# u in {u0=ask the agent, u1=consult an accountable counterpart, u2=bind a counterpart into the outcome}.
# A[o, s] = P(o | s) is the noisy readout of accountability status; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.6 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.6, 0.4, 2.2).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.55, 0.30, 0.15).
# Worked one-step values at the initial prior D = (0.72, 0.19, 0.09):
#    u0: EU=-0.733, IG=0.130, neg-EFE=-0.603, q(pi)=0.000
#    u1: EU= 0.189, IG=0.205, neg-EFE= 0.393, q(pi)=0.992
#    u2: EU=-0.095, IG=0.231, neg-EFE= 0.136, q(pi)=0.008
# The pragmatic term rewards shared decisions with stakes and penalizes stake-free agreement;
# the epistemic term rewards outcomes that separate avoidance, challenge, and shared commitment.
# Over the 21x21 belief simplex u1 has the highest mean IG (0.207) and is IG-optimal in 103/231
# grid beliefs (u2 98, u0 30); u2 is slightly more informative than u1 at the skeptical prior D
# (0.231 vs 0.205) because it separates stalled, converted, and eroded outcomes, but u1 wins at
# D on pragmatic EU. u0 is never EFE-optimal anywhere on the simplex (0/231) and is a foil.
# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (consult);
# at high belief in s1 it selects u2 (bind). On seed 0 the rollout is [1,2,1,1,1,2,1,2,1,2]
# (counts [0,6,4], max share 0.600), with switches driven by observations rather than fixed cycling.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=10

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
num_timesteps: 10

## Footer

Accountable-Cofounder Escalation v3 - GNN representation of a16z Big Ideas 2027 idea M32 (Emily Bennett: "Your agents don’t have skin in the game").
Illustrative 3x3x3 categorical POMDP with v2/v3 Active Inference refinement (distinct model-specific dynamics, state-contingent policy, pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
