# GNN Model: Physical Design Verification Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Physical Design Verification Loop

## ModelAnnotation

A categorical Active Inference model of Shangda Xu's "The next killer model use case is physical design" thesis in which electrical and mechanical engineering gets the fast edit-check-retry loop that LLMs first brought to coding, tempered by a slower and less deterministic physical world. The decision maker is a physical-design engineer or AI design agent choosing the next verification step for a design. Hidden states are s[0]=unverified design, s[1]=digitally verified design, and s[2]=physically validated prototype; observations are o[0]=verification failures, o[1]=digital checks pass, and o[2]=physical test confirms. Actions are u[0]=run AI edit-and-check CAD loop, u[1]=run simulation and world model, and u[2]=build, measure, and test. C={(-2.2, 0.7, 2.2)} prefers physical confirmation over digital checks passing over verification failures, while D starts mostly unverified with residual mass on digitally verified designs. Because physical non-determinism and lossy readbacks hide the true verification stage, the adaptive policy edits and checks when failures or uncertainty dominate, runs build-measure-test once digital checks pass, uses simulation to explore and preserve a validated prototype, and reopens verification if a failure signal appears. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms; columns s[0..2]
B[3,3,3,type=float]     # Transition P(s' | s, u): slices u[0]=edit-and-check CAD, u[1]=simulation/world model, u[2]=build/measure/test; rows s', columns s
C[3,type=float]         # Log-preference over observations: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms
D[3,1,type=float]       # Prior over hidden states: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Predicted belief over next hidden state s'[0..2]
o[3,1,type=int]         # Observation index: o[0]=failures, o[1]=digital checks pass, o[2]=physical test confirms
u[1,type=int]           # Chosen action index: u[0]=edit-and-check CAD, u[1]=simulation/world model, u[2]=build/measure/test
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
# o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms.
# s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype.
# Columns sum to 1; physical non-determinism makes verification readouts noisy.
A={
  (0.78, 0.14, 0.05),
  (0.17, 0.68, 0.20),
  (0.05, 0.18, 0.75)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2];
# every column sums to 1.
# u[0]=AI edit-and-check CAD loop: repairs unverified designs toward digital
#   verification, but editing a validated prototype reopens verification.
# u[1]=simulation and world model: premature on unverified designs, deepens
#   digital verification, and preserves a validated prototype without a rebuild.
# u[2]=build, measure, and test: wasteful from unverified, converts digitally
#   verified designs strongly to physically validated, and churns a validated design.
B={
  ( (0.30, 0.25, 0.20),
    (0.62, 0.60, 0.45),
    (0.08, 0.15, 0.35) ),
  ( (0.65, 0.10, 0.02),
    (0.30, 0.62, 0.13),
    (0.05, 0.28, 0.85) ),
  ( (0.70, 0.08, 0.05),
    (0.20, 0.22, 0.30),
    (0.10, 0.70, 0.65) )
}

# C: log preferences that favor a confirmed working design: o[2] > o[1] > o[0].
C={(-2.2, 0.7, 2.2)}

# D: start mostly unverified before the loop has run, with some digital verification.
D={(0.55, 0.30, 0.15)}

# E: mild habit prior across the three loop actions.
E={(0.35, 0.35, 0.30)}

## Equations

# Generative model over hidden design status s in {s[0]=unverified design,
# s[1]=digitally verified design, s[2]=physically validated prototype}, observations
# o in {o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms},
# and actions u in {u[0]=AI edit-and-check CAD loop, u[1]=simulation/world model,
# u[2]=build, measure, and test}.
# A[o,s] = P(o | s); B[u,s',s] = P(s' | s,u) with action slices, rows s', columns s.
#
# 1. Prediction from current belief q(s):
#      q(s' | u) = B[u] q(s) = sum_s B[u,s',s] q(s)
#      q(o | u)  = A q(s')  = sum_{s'} A[o,s'] q(s' | u)
# 2. Bayesian belief update after observing a rule check, simulation, or test o_t:
#      q(s_t) proportional to P(o_t | s_t) * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    normalized over s_t, because the true verification stage is hidden.
# 3. Pragmatic value (expected utility) of action u:
#      EU(u) = sum_o q(o | u) C[o], with C[o[2]] > C[o[1]] > C[o[0]].
# 4. Epistemic value (expected state information gain) of action u:
#      IG(u) = I(S'; O | u) = sum_{s'} sum_o q(s' | u) A[o,s'] log(A[o,s'] / q(o | u)).
#    Fast edit-and-check and simulation actions that spread verification stages have
#    high IG when the design's true status is ambiguous.
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#      neg-EFE(u) = EU(u) + IG(u)
#    where EU(u) is the pragmatic term and IG(u) is the epistemic term.
# 6. Policy posterior and action selection with policy precision gamma = 16:
#      q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)),   u_t ~ q(pi).
# The adaptive policy edits when verification failures or uncertainty dominate, runs
# physical build-measure-test once digital checks pass, and uses simulation to
# preserve a validated prototype; new failures reopen the edit-and-check loop.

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

Physical Design Verification Loop v2 - GNN representation of a16z Big Ideas 2027 idea M04 (Shangda Xu, Growth: "The next killer model use case is physical design").
Refined for v2 Active Inference with state-contingent edit-check, simulation, and physical build-test dynamics.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
