# GNN Model: Coordination-Aware Change Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A compact categorical Active Inference model of the coordination capability thesis in "Human coordination becomes a model capability", in which the decision maker is an enterprise change agent—a model pursuing a long-horizon reorganization or diffusion objective—choosing how to handle an organizational coordination bottleneck. Hidden state s[0] is coordination blocked, s[1] is human coordination in progress, and s[2] is coordination unlocked and diffusing; observations o[0] are stalled and misaligned, o[1] is responsive engagement, and o[2] is aligned adoption; actions u[0] push autonomously through tools, u[1] call the right human who can change incentives or authority, and u[2] parallelize stakeholder outreach. The preference vector C favors aligned adoption o[2] > o[1] > o[0], and the prior D starts mostly in the coordination-blocked state s[0] with residual uncertainty. Because the agent cannot directly observe whether stakeholders are actually aligned or merely responsive—only noisy signals of refusal, engagement, or adoption arrive—it must infer the coordination state. The redesigned transitions make action suitability belief-contingent: autonomous pushing stalls in blockage, calling the right human is the strongest route out of blockage into engagement and remains strong into adoption, and parallel stakeholder outreach becomes the strongest route once engagement exists and sustains diffusion. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption
D[3,1,type=float]       # Prior over initial hidden states: s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked and diffusing
E[3,type=float]         # Habit prior over actions: u[0]=push autonomously, u[1]=call the right human, u[2]=parallelize stakeholder outreach
s[3,1,type=float]       # Current hidden-state belief over s[0]=blocked, s[1]=coordination in progress, s[2]=unlocked and diffusing
s_prime[3,1,type=float] # Next hidden-state belief over s'[0]=blocked, s'[1]=coordination in progress, s'[2]=unlocked and diffusing
o[3,1,type=int]         # Observation: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption
u[1,type=int]           # Chosen action index: u[0]=push autonomously, u[1]=call the right human, u[2]=parallelize stakeholder outreach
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

# A: noisy readout of organizational coordination state; rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption.
A={
  (0.82, 0.13, 0.05),
  (0.13, 0.72, 0.15),
  (0.05, 0.15, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked and diffusing.
# Action 0 = u[0] push autonomously: stalls and keeps s[0], weak from engagement, erodes s[2].
# Action 1 = u[1] call the right human: strongest s[0]->s[1] route, strong s[1]->s[2], weak at sustaining s[2].
# Action 2 = u[2] parallelize stakeholder outreach: weak from blocked, moderate from engagement, strongly sustains s[2].
B={
  ( (0.88, 0.48, 0.25),
    (0.10, 0.47, 0.45),
    (0.02, 0.05, 0.30) ),
  ( (0.42, 0.10, 0.18),
    (0.52, 0.44, 0.52),
    (0.06, 0.46, 0.30) ),
  ( (0.62, 0.12, 0.03),
    (0.34, 0.45, 0.10),
    (0.04, 0.43, 0.87) )
}

# C: log preferences that favor aligned adoption: o[0] < o[1] < o[2].
C={(-2.2, 0.0, 2.2)}

# D: start heavily on the coordination-blocked state while retaining uncertainty over engagement and diffusion.
D={(0.66, 0.21, 0.13)}

# E: habit prior leans toward pushing autonomously with tools.
E={(0.46, 0.32, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption,
# and s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked
# and diffusing; B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=push autonomously,
# u[1]=call the right human, u[2]=parallelize stakeholder outreach.
# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').
# Bayesian belief update after observation o_t:
#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o],
#   which rewards actions whose predicted observations move toward o[2]=aligned adoption.
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),
#   which rewards outreach that distinguishes a stalled from a responsive or aligned organization.
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u),
#   where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.
# Model-specific reading: while belief favors s[0], calling the right human u[1] beats autonomous
# pushing u[0] and parallel outreach u[2]; once belief shifts to s[1], u[1] and u[2] both advance
# adoption with u[1] slightly favored; once s[2] is credible, parallel outreach u[2] sustains diffusion.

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

Coordination-Aware Change Agent v2 (Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M09 (Anish Acharya, Apps: "Human coordination becomes a model capability").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
