# GNN Model: AI-Native Student Venture Launch

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

AI-Native Student Venture Launch

## ModelAnnotation

A compact categorical Active Inference model of the student-entrepreneurship thesis in "The billion $ lemonade stand". The decision maker is a young AI-native founder (a student) deciding what kind of venture to pursue and when to scale it with a fleet of agents. Hidden state s tracks the venture's traction stage: a passion experiment before real market pull (s[0]), a niche product launched and serving an engaged audience (s[1]), and a global breakout business (s[2]). Observations o are noisy readouts of traction: lemonade-stand traction (o[0]), niche traction (o[1]), and breakout traction (o[2]). Actions u are build a small lemonade stand (u[0]), launch a niche passion product with the agent fleet (u[1]), and scale the niche product globally (u[2]). The preference vector C ranks breakout traction above niche traction above lemonade-stand traction (o[0] < o[1] < o[2]), and the prior D starts mostly in the passion-experiment state with agents ready to launch. Inference is needed because tiny local sales, niche adoption, and breakout signals are noisy indicators of whether a niche has found real pull. The designed adaptive policy launches a niche product when only a passion experiment is believed, scales it globally once niche traction is observed, and keeps launching adjacent niche products when breakout traction is believed so the venture does not collapse back into a small local experiment. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action, next state, previous state
C[3,type=float]         # Log-preference over o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction
D[3,1,type=float]       # Prior over s[0]=passion experiment, s[1]=niche product launched, s[2]=global breakout business
E[3,type=float]         # Habit prior over u[0]=small lemonade stand, u[1]=launch niche passion product, u[2]=scale niche product globally
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0..2]
u[1,type=int]           # Chosen action index u[0..2]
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

# A: noisy readout of venture traction; columns are P(o|s) and sum to 1.
# Hidden states: s[0]=passion experiment, s[1]=niche product launched,
# s[2]=global breakout business.
# Observations: o[0]=lemonade-stand traction, o[1]=niche traction,
# o[2]=breakout traction.
A={
  (0.78, 0.10, 0.08),
  (0.14, 0.70, 0.16),
  (0.08, 0.20, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=build a small lemonade stand: keeps the venture in a small local
# passion experiment and stalls scaling.
# Action u[1]=launch a niche passion product: moves a passion experiment into a
# launched niche and, once breakout is achieved, launching adjacent niche products
# with the agent fleet sustains global breakout while sometimes dropping back to
# niche-only traction.
# Action u[2]=scale the niche product globally: moves a launched niche into global
# breakout; scaling before a niche launch mostly stalls, and further scaling from an
# already global business is less sustaining than launching new niches.
B={
  ( (0.82, 0.18, 0.10),
    (0.14, 0.66, 0.26),
    (0.04, 0.16, 0.64) ),
  ( (0.12, 0.08, 0.04),
    (0.80, 0.58, 0.26),
    (0.08, 0.34, 0.70) ),
  ( (0.34, 0.06, 0.06),
    (0.46, 0.14, 0.32),
    (0.20, 0.80, 0.62) )
}

# C: log preferences favor breakout traction: o[0] lemonade-stand < o[1] niche
# traction < o[2] breakout traction.
C={(-2.0, 0.5, 2.6)}

# D: start mostly in the passion-experiment state with agents ready to launch.
D={(0.66, 0.22, 0.12)}

# E: habit prior leans toward launching a niche product with agents.
E={(0.40, 0.34, 0.26)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=lemonade-stand traction, o[1]=niche traction, o[2]=breakout traction,
# and s[0]=passion experiment, s[1]=niche product launched,
# s[2]=global breakout business.
# Prediction: q(s') = B[u] q(s) for u in {small lemonade stand, launch niche passion
# product, scale niche product globally}; q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of observed traction):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about traction stage s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Launching a niche product is pragmatic in the
# passion-experiment state, scaling is pragmatic once niche traction appears, and
# launching adjacent niches sustains breakout; IG rewards launches that reveal
# whether traction is local, niche, or breakout.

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
gamma: 16.0

## Footer

AI-Native Student Venture Launch v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M29 (Jonathan Lai: "The billion $ lemonade stand").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
