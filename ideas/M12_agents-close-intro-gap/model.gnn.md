# GNN Model: Mutual-Consent Introduction Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Mutual-Consent Introduction Agent

## ModelAnnotation

A compact categorical Active Inference model of the mutual-consent introduction thesis in "Agents close the gap between people who should know each other", in which the decision maker is a personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction. Hidden state s tracks progress toward a warm introduction: overlap unsurfaced (s0), overlap identified with consent unconfirmed (s1), or mutual consent confirmed (s2). Observations o are noisy readouts of the agent-to-agent comparison—no overlap or a decline (o0), a one-sided or uncertain signal (o1), and a mutual yes (o2)—and actions u are scan for overlaps as a standing background job (u0), compare privately agent-to-agent (u1), and make the introduction (u2). The preference vector C favors mutual consent (o2 > o1 > o0), and D starts most mass on the unsurfaced-overlap state. This is a coarse illustrative decision architecture, not an empirical forecast of introduction or consent rates.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]    # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]      # Prior over initial hidden states
E[3,type=float]        # Habit prior over actions
s[3,1,type=float]      # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]        # Observation
u[1,type=int]          # Chosen action index
π[3,type=float]        # Policy over the three actions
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

# A: noisy readout of agent-to-agent match and consent signals; columns are P(o | s) and sum to 1.
A={
  (0.78, 0.16, 0.03),
  (0.16, 0.68, 0.11),
  (0.06, 0.16, 0.86)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = scan for overlaps, action 1 = compare privately agent-to-agent, action 2 = make the introduction.
B={
  ( (0.52, 0.16, 0.14),
    (0.40, 0.70, 0.24),
    (0.08, 0.14, 0.62) ),
  ( (0.24, 0.07, 0.03),
    (0.58, 0.33, 0.12),
    (0.18, 0.60, 0.85) ),
  ( (0.62, 0.30, 0.02),
    (0.26, 0.42, 0.10),
    (0.12, 0.28, 0.88) )
}

# C: log preferences that favor mutual consent: o0 < o1 < o2.
C={(-2.4, 0.2, 2.2)}

# D: start heavily on the unsurfaced-overlap state.
D={(0.62, 0.26, 0.12)}

# E: habit prior leans toward broad scanning.
E={(0.42, 0.36, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes scanning the main route to identify overlap, private agent-to-agent comparison the strongest route to confirmed mutual consent, and premature introductions likely to be declined and regress.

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

Mutual-Consent Introduction Agent v1 - GNN representation of a16z Big Ideas 2027 idea M12 (Erik Torenberg, New Media: "Agents close the gap between people who should know each other").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
