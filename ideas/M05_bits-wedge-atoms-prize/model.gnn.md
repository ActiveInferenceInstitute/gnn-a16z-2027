# GNN Model: Bits-to-Atoms Crossing

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Bits-to-Atoms Crossing

## ModelAnnotation

A categorical Active Inference model of Troy Kirwin's "Bits are the wedge, atoms are the prize" thesis in which software-native vertical startups cross into the physical world as robotic foundation models, catalog hardware, and teleoperation lower the hardware barrier. The decision maker is a software-native founder in a niche vertical who must infer the team's true crossing stage from sparse physical deployment signals. Hidden states are s[0]=bits-only wedge, s[1]=assisted atoms deployment, and s[2]=owned autonomous operations; observations are o[0]=bits-only traction, o[1]=partial-autonomy atoms, and o[2]=autonomous physical work. Actions are u[0]=deepen the bits operating system, u[1]=deploy glasses and teleoperation, and u[2]=deploy an autonomous machine fleet. C={(-1.8, 0.3, 2.4)} prefers autonomous physical work over partial-autonomy atoms over bits-only traction, while D starts mostly in the bits-only wedge with residual uncertainty about field activity. The adaptive policy deploys glasses and teleoperation when the team is bits-only or crossing is uncertain, commits to an autonomous fleet once assisted deployment is evidenced, and deepens the bits operating system to orchestrate a mature fleet, returning to assisted deployment if observations revert to bits-only traction. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work; columns s[0..2]
B[3,3,3,type=float]     # Transition P(s' | s, u): slices u[0]=deepen bits OS, u[1]=deploy glasses/teleop, u[2]=deploy autonomous fleet; rows s', columns s
C[3,type=float]         # Log-preference over observations: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work
D[3,1,type=float]       # Prior over hidden states: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Predicted belief over next hidden state s'[0..2]
o[3,1,type=int]         # Observation index: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work
u[1,type=int]           # Chosen action index: u[0]=deepen bits OS, u[1]=deploy glasses/teleop, u[2]=deploy autonomous fleet
π[3,type=float]         # Policy posterior over the three actions u[0..2]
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

# A: P(o | s); rows are observations o[0..2], columns are hidden states s[0..2].
# o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work.
# s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations.
# Columns sum to 1; sparse field data and human-guided workflows make stage readouts noisy.
A={
  (0.76, 0.16, 0.05),
  (0.18, 0.69, 0.20),
  (0.06, 0.15, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0]=deepen the bits operating system: mostly keeps a bits-only team in its
#   software wedge, supports orchestration of assisted work, and preserves and
#   orchestrates owned autonomous operations best once they exist.
# u[1]=deploy glasses and teleoperation: moves a bits-only team strongly toward
#   assisted deployment while accumulating physical training data.
# u[2]=deploy an autonomous fleet: premature from a bits-only wedge, but converts
#   an assisted team strongly into owned autonomous operations and expands a fleet
#   with some integration churn.
B={
  ( (0.55, 0.10, 0.02),
    (0.35, 0.62, 0.10),
    (0.10, 0.28, 0.88) ),
  ( (0.20, 0.06, 0.04),
    (0.62, 0.56, 0.22),
    (0.18, 0.38, 0.74) ),
  ( (0.65, 0.06, 0.08),
    (0.25, 0.22, 0.24),
    (0.10, 0.72, 0.68) )
}

# C: log preferences that favor owned autonomous physical operations: o[2] > o[1] > o[0].
C={(-1.8, 0.3, 2.4)}

# D: start in the bits-only wedge with strong vertical software ownership and
# residual uncertainty about field deployment activity.
D={(0.65, 0.25, 0.10)}

# E: habit prior tilted toward deepening the bits operating system, the founding
# team's native software wedge.
E={(0.46, 0.31, 0.23)}

## Equations

# Generative model over hidden crossing stage s in {s[0]=bits-only wedge,
# s[1]=assisted atoms deployment, s[2]=owned autonomous operations}, observations
# o in {o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work},
# and actions u in {u[0]=deepen bits operating system, u[1]=deploy glasses and teleoperation,
# u[2]=deploy autonomous machine fleet}.
# A[o,s] = P(o | s); B[u,s',s] = P(s' | s,u) with action slices, rows s', columns s.
#
# 1. Prediction from current belief q(s):
#      q(s' | u) = B[u] q(s) = sum_s B[u,s',s] q(s)
#      q(o | u)  = A q(s')  = sum_{s'} A[o,s'] q(s' | u)
# 2. Bayesian belief update after observing deployment data or traction o_t:
#      q(s_t) proportional to P(o_t | s_t) * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    normalized over s_t, because the true crossing stage is hidden.
# 3. Pragmatic value (expected utility) of action u:
#      EU(u) = sum_o q(o | u) C[o], with C[o[2]] > C[o[1]] > C[o[0]].
# 4. Epistemic value (expected state information gain) of action u:
#      IG(u) = I(S'; O | u) = sum_{s'} sum_o q(s' | u) A[o,s'] log(A[o,s'] / q(o | u)).
#    Deploying glasses and teleoperation spreads predicted crossing stages and
#    generates footage, giving high IG when the team's crossing stage is uncertain.
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#      neg-EFE(u) = EU(u) + IG(u)
#    where EU(u) is the pragmatic term and IG(u) is the epistemic term.
# 6. Policy posterior and action selection with policy precision gamma = 16:
#      q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)),   u_t ~ q(pi).
# The adaptive policy deploys glasses/teleoperation from the bits wedge, commits
# to an autonomous fleet once assisted deployment is established, and deepens the
# bits operating system to orchestrate a mature fleet.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=18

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
num_timesteps: 18

## Footer

Bits-to-Atoms Crossing v2 - GNN representation of a16z Big Ideas 2027 idea M05 (Troy Kirwin, Speedrun: "Bits are the wedge, atoms are the prize").
Refined for v2 Active Inference with state-contingent bits-OS, glasses/teleoperation, and autonomous-fleet dynamics.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
