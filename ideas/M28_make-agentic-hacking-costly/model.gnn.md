# GNN Model: Deception-Defense Cost Raiser

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Deception-Defense Cost Raiser

## ModelAnnotation

A compact categorical Active Inference model of the active-defense thesis in "Making agentic hacking more costly". The decision maker is a security operations lead choosing countermeasures against automated agentic intrusions. Hidden state s tracks the defensive equilibrium in three states: a cheap automated intrusion (s0), an attacker entangled in deception (s1), and a tenable equilibrium restored (s2). Observations o are noisy readouts of the engagement: an intrusion progressing cheaply (o0), an agent entangled or breaking rules (o1), and attack cost raised (o2). Actions u are passive controls (u0), deploy decoys and traps (u1), and deploy agent challenges (u2). The preference vector C favors a restored tenable equilibrium over an entangled agent and an entangled agent over a cheap intrusion, while D starts mostly in the cheap automated intrusion state. This is an illustrative 3x3x3 decision architecture, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]      # Likelihood P(o | s): rows observations, columns hidden states
B[3,3,3,type=float]     # Transition tensor: action, next state, previous state
C[3,type=float]        # Log-preference vector over observations
D[3,1,type=float]       # Prior over initial hidden states
E[3,type=float]         # Habit prior over actions
s[3,1,type=float]       # Current hidden-state belief
s_prime[3,1,type=float] # Next hidden-state belief
o[3,1,type=int]         # Observation
u[1,type=int]           # Chosen action index
π[3,type=float]         # Policy over the three actions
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

# A: noisy readout of the defensive equilibrium; columns are P(o | s) and sum to 1.
# Observations: o0 = intrusion progressing cheaply, o1 = agent entangled or breaking rules,
# o2 = attack cost raised. Hidden states: s0 = cheap automated intrusion,
# s1 = attacker entangled in deception, s2 = tenable equilibrium restored.
A={
  (0.72, 0.16, 0.08),
  (0.18, 0.66, 0.22),
  (0.10, 0.18, 0.70)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = passive controls, action 1 = deploy decoys and traps,
# action 2 = deploy agent challenges.
B={
  ( (0.66, 0.28, 0.12),
    (0.24, 0.58, 0.22),
    (0.10, 0.14, 0.66) ),
  ( (0.26, 0.10, 0.05),
    (0.62, 0.72, 0.19),
    (0.12, 0.18, 0.76) ),
  ( (0.18, 0.07, 0.03),
    (0.42, 0.41, 0.15),
    (0.40, 0.52, 0.82) )
}

# C: log preferences that favor raising attacker cost: o0 < o1 < o2.
C={(-2.4, 0.6, 1.8)}

# D: start mostly in cheap automated intrusion with attack cost near zero.
D={(0.70, 0.18, 0.12)}

# E: habit prior leans toward passive controls.
E={(0.52, 0.26, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# In this model B encodes how passive controls, decoys and traps, and agent
# challenges move a defender from cheap automated intrusion to entanglement and
# finally to a restored tenable equilibrium.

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

Deception-Defense Cost Raiser v1 - GNN representation of a16z Big Ideas 2027 idea M28 (Matt Gleason: "Making agentic hacking more costly").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
