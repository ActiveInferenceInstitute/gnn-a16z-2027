# GNN Model: Mutual-Consent Introduction Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A compact categorical Active Inference model of the mutual-consent introduction thesis in "Agents close the gap between people who should know each other", in which the decision maker is a personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction. Hidden state s tracks progress toward a warm introduction: s[0] is overlap unsurfaced, s[1] is overlap identified with consent unconfirmed, and s[2] is mutual consent confirmed. Observations o are noisy readouts of the agent-to-agent comparison: o[0] is no overlap or a decline, o[1] is a one-sided or uncertain signal, and o[2] is a mutual yes. Actions u are u[0] scan for overlaps as a standing background job, u[1] compare privately agent-to-agent, and u[2] make the introduction. C prefers mutual consent (o[2] > o[1] > o[0]); D starts heavily on the unsurfaced-overlap state because most people who should know each other have not met and discovery usually depends on luck. Since the agent cannot directly observe whether both people would welcome an introduction, it must infer overlap and consent from quiet comparison signals and act accordingly: scan while overlap is unsurfaced, compare privately once a match appears, and make the introduction only when mutual consent is credible. Premature introductions without consent are likely to be declined and regress. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=no overlap/decline, o[1]=uncertain signal, o[2]=mutual yes
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=overlap unsurfaced, s[1]=overlap identified/consent unconfirmed, s[2]=mutual consent confirmed
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes
u[1,type=int]           # u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction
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

# A: noisy readout of agent-to-agent match and consent signals; columns are P(o | s) and sum to 1.
# o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes.
A={
  (0.78, 0.16, 0.04),
  (0.16, 0.67, 0.12),
  (0.06, 0.17, 0.84)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = scan for overlaps, u[1] = compare privately agent-to-agent,
# u[2] = make the introduction.
B={
  ( (0.20, 0.22, 0.30),
    (0.68, 0.58, 0.45),
    (0.12, 0.20, 0.25) ),
  ( (0.55, 0.06, 0.08),
    (0.35, 0.24, 0.27),
    (0.10, 0.70, 0.65) ),
  ( (0.68, 0.30, 0.05),
    (0.25, 0.58, 0.20),
    (0.07, 0.12, 0.75) )
}

# C: log preferences that favor mutual consent: o[0] < o[1] < o[2].
C={(-2.4, 0.2, 2.2)}

# D: start heavily on the unsurfaced-overlap state.
D={(0.62, 0.26, 0.12)}

# E: habit prior leans toward broad scanning.
E={(0.40, 0.36, 0.24)}

## Equations

# Model-specific generative model (M12):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=mutual yes.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Scanning surfaces overlaps, private comparison
# establishes consent, and making the introduction only after consent persists;
# premature introductions are likely to be declined and regress.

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

Mutual-Consent Introduction Agent v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M12 (Erik Torenberg, New Media: "Agents close the gap between people who should know each other").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
