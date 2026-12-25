# GNN Model: Design-Partner Discovery Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Design-Partner Discovery Loop

## ModelAnnotation

A compact illustrative categorical Active Inference model of the design-partner-first playbook in "Build with them, not for them", where the decision maker is the founder of a pre-seed or seed-stage startup choosing how to run the next cycle of the discovery loop. Hidden state s tracks the product's evidence position: speculative build on whiteboard assumptions (s0), partner-shaped learning with a committed design partner (s1), or validated pull with paid contracts and expansion (s2). Observations o are noisy readouts of the loop: thin or no sign-up (o0), partner engagement with real documents and fast fixes (o1), and paid pull and expansion (o2). Actions u are build from the whiteboard (u0), co-build with a design partner (u1), and test paid pull with prospects and agreed success metrics (u2). C=(-2.4, 0.3, 2.1) orders o0 < o1 < o2, and D=(0.68, 0.22, 0.10) starts near the speculative-build state with meaningful uncertainty because the founder begins without a committed partner or real workflow evidence. Because the evidence position is only observed through noisy partner and prospect signals, the founder must infer it and act accordingly: co-build to escape speculative building, test paid pull to convert partner engagement into validated pull, and keep co-building to sustain validated pull rather than repeatedly pressing conversion or falling back to whiteboard building. This is an illustrative 3x3x3 categorical POMDP and not an empirical forecast of startup or product-discovery outcomes.

## StateSpaceBlock

# Hidden states s: s[0]=speculative build, s[1]=partner-shaped learning, s[2]=validated pull
# Observations o: o[0]=thin or no sign-up, o[1]=partner engagement, o[2]=paid pull and expansion
# Actions u: u[0]=build from whiteboard, u[1]=co-build with design partner, u[2]=test paid pull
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

# A: noisy readout of the loop state; rows are observations, columns are hidden states, every column sums to 1.
A={
  (0.78, 0.16, 0.05),
  (0.17, 0.68, 0.17),
  (0.05, 0.16, 0.78)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = build from the whiteboard, action 1 = co-build with a design partner,
# action 2 = test paid pull.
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

# C: log preferences that favor validated pull: o0 < o1 < o2.
C={(-2.4, 0.3, 2.1)}

# D: start skeptical, near the speculative-build state, with meaningful uncertainty.
D={(0.68, 0.22, 0.10)}

# E: habit prior tilted toward the old build-first playbook.
E={(0.45, 0.35, 0.20)}

## Equations

# Generative model for the Design-Partner Discovery Loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=speculative build, s1=partner-shaped learning, s2=validated pull},
# o in {o0=thin or no sign-up, o1=partner engagement, o2=paid pull and expansion},
# u in {u0=build from whiteboard, u1=co-build with design partner, u2=test paid pull}.
# A[o, s] = P(o | s) is the noisy readout of the evidence position; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o], with C = (C[o0], C[o1], C[o2]) = (-2.4, 0.3, 2.1).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0.
# The pragmatic term EU(u) rewards moving beliefs toward o2 (paid pull) and away from o0;
# the epistemic term IG(u) rewards actions whose outcomes sharpen belief about whether the
# loop is in speculative build, partner-shaped learning, or validated pull.
# Action selection: u_t ~ q(pi = u). At high belief in s0 the policy selects u1 (co-build);
# at high belief in s1 it selects u2 (test paid pull); at high belief in s2 it returns to
# u1 to sustain validated pull, switching back to u2 when evidence decays to s1.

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

Design-Partner Discovery Loop v2 - GNN representation of a16z Big Ideas 2027 idea M31 (Marcus Segal: "Build with them, not for them").
Illustrative 3x3x3 categorical POMDP with v2 Active Inference refinement (state-contingent policy with pragmatic and epistemic value); not an empirical forecast.

## Signature

pending
