# GNN Model: Coordination-Aware Change Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A compact categorical Active Inference model of the coordination capability thesis in "Human coordination becomes a model capability", in which the decision maker is an enterprise change agent, a model pursuing a long-horizon reorganization or diffusion objective, choosing how to handle an organizational coordination bottleneck. Hidden state s tracks coordination progress: s[0] is coordination blocked, s[1] is human coordination in progress, and s[2] is coordination unlocked and diffusing. Observations o are noisy readouts of organizational response: o[0] is stalled and misaligned, o[1] is responsive engagement, and o[2] is aligned adoption. Actions u are u[0] push autonomously through software tools, u[1] call the right human who can change incentives or authority, and u[2] parallelize stakeholder outreach and meetings. C prefers aligned adoption (o[2] > o[1] > o[0]); D starts mostly on the coordination-blocked state because enterprises face coordination-bound work that model intelligence alone does not unlock. Since the model cannot directly observe whether a block is a genuine authority or incentive conflict or simply inertia, it must infer the coordination state from human responses and allocate its effort accordingly: call the right human while blocked, then parallelize outreach once engagement is under way. The model is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or a test of the thesis.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor B[u, s', s] = P(s' | s, u)
C[3,type=float]         # Log-preference over o[0]=stalled, o[1]=responsive engagement, o[2]=aligned adoption
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief over s: s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=unlocked and diffusing
s_prime[3,1,type=float] # Predicted next-state belief over s[0..2]
o[3,1,type=int]         # o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption
u[1,type=int]           # u[0]=push autonomously, u[1]=call the right human, u[2]=parallelize stakeholder outreach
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

# A: noisy readout of organizational coordination state; columns are P(o | s) and sum to 1.
# o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption.
A={
  (0.76, 0.17, 0.04),
  (0.17, 0.67, 0.15),
  (0.07, 0.16, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0] = push autonomously, u[1] = call the right human,
# u[2] = parallelize stakeholder outreach.
B={
  ( (0.72, 0.35, 0.20),
    (0.20, 0.50, 0.30),
    (0.08, 0.15, 0.50) ),
  ( (0.15, 0.10, 0.08),
    (0.70, 0.30, 0.27),
    (0.15, 0.60, 0.65) ),
  ( (0.40, 0.05, 0.04),
    (0.45, 0.25, 0.20),
    (0.15, 0.70, 0.76) )
}

# C: log preferences that favor aligned adoption: o[0] < o[1] < o[2].
C={(-2.3, 0.0, 2.2)}

# D: start heavily on the coordination-blocked state.
D={(0.64, 0.24, 0.12)}

# E: habit prior leans toward pushing autonomously with tools.
E={(0.42, 0.34, 0.24)}

## Equations

# Model-specific generative model (M09):
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o, s] = P(o | s) and B[u, s', s] = P(s' | s, u).
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to exp( log(A^T o_t) + log(E_{q(s_{t-1})}[B[:, s_{t-1}, u_{t-1}]]) ).
# Pragmatic value (expected utility over observations):
#   EU(u) = sum_o q(o | u) C[o], favoring o[2]=aligned adoption.
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s',o) log(A[o,s'] / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(pi). Autonomous tool pushing stalls against a
# coordination block, calling the right human resolves blockage, and parallel
# stakeholder outreach is the strongest path from engagement to diffusion.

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

Coordination-Aware Change Agent v2 - Active Inference refinement of the GNN representation of a16z Big Ideas 2027 idea M09 (Anish Acharya, Apps: "Human coordination becomes a model capability").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
