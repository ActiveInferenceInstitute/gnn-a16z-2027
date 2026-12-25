# GNN Model: Accountable-Cofounder Escalation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Accountable-Cofounder Escalation

## ModelAnnotation

A compact illustrative categorical Active Inference model of the accountability thesis in "Your agents don’t have skin in the game", where the decision maker is a solo founder deciding how to pressure-test a consequential assumption or avoidant decision when AI agents can execute but have no stake in the outcome. Hidden state s tracks the accountability status of the decision: an unchecked assumption or avoidance pattern (s0), an accountable challenge engaged by a trusted human counterpart (s1), or a shared-consequence commitment with real stakes (s2). Observations o are noisy readouts of that status: stake-free agreement or avoidance (o0), a trusted objection raised (o1), and a shared decision with stakes (o2). Actions u are ask the agent (u0), consult an accountable counterpart such as an involved investor, founder peer, or early hire with equity (u1), and bind a counterpart into the outcome through meaningful equity or shared commitments (u2). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, and D=(0.72, 0.19, 0.09) starts with most mass on the unchecked-assumption state with meaningful uncertainty because execution agents are the default and no accountable counterpart has yet been engaged. Because accountability status is not directly observed and agent agreement is easy to mistake for judgment, the founder must infer it and act accordingly: consult a counterpart to surface a trusted objection, bind that counterpart into shared consequences once a challenge is real, and keep consulting to sustain the commitment. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecast or evidence that cofounders outperform solo founders.

## StateSpaceBlock

# Hidden states s: s[0]=unchecked assumption, s[1]=accountable challenge engaged, s[2]=shared-consequence commitment
# Observations o: o[0]=stake-free agreement or avoidance, o[1]=trusted objection raised, o[2]=shared decision with stakes
# Actions u: u[0]=ask the agent, u[1]=consult an accountable counterpart, u[2]=bind a counterpart into the outcome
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

# A: noisy readout of the accountability state; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ask the agent, action 1 = consult an accountable counterpart,
# action 2 = bind a counterpart into the outcome.
B={
  ( (0.78, 0.45, 0.25),
    (0.17, 0.42, 0.45),
    (0.05, 0.13, 0.30) ),
  ( (0.14, 0.06, 0.04),
    (0.78, 0.68, 0.42),
    (0.08, 0.26, 0.54) ),
  ( (0.70, 0.04, 0.10),
    (0.22, 0.16, 0.55),
    (0.08, 0.80, 0.35) )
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
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.6, 0.4, 2.2).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (shared decision with stakes) and
# away from o0; the epistemic term IG(u) rewards actions whose outcomes sharpen belief about
# whether an assumption is unchecked, challenged, or jointly owned.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy selects u1 (consult);
# at high belief in s1 it selects u2 (bind into the outcome); at high belief in s2 it returns
# to u1 to keep accountable judgment in the loop, switching back to u2 when commitment decays.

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

Accountable-Cofounder Escalation v2 - GNN representation of a16z Big Ideas 2027 idea M32 (Emily Bennett: "Your agents don’t have skin in the game").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
