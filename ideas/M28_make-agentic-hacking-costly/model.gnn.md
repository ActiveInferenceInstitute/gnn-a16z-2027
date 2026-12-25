# GNN Model: Deception-Defense Cost Raiser

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Deception-Defense Cost Raiser

## ModelAnnotation

A compact categorical Active Inference model of the active-defense thesis in "Making agentic hacking more costly". The decision maker is a security operations lead choosing countermeasures against automated agentic intrusions whose progress is only partially observable. Hidden state s tracks the defensive equilibrium: a cheap automated intrusion advancing at machine speed (s[0]), an attacker entangled in deception (s[1]), and a tenable equilibrium restored (s[2]). Observations o are noisy readouts of the engagement: an intrusion progressing cheaply (o[0]), an agent entangled or breaking rules (o[1]), and attack cost raised (o[2]). Actions u are passive controls (u[0]), deploy decoys and traps (u[1]), and deploy agent challenges (u[2]). The preference vector C ranks a restored tenable equilibrium above an entangled agent above cheap intrusion (o[0] < o[1] < o[2]), and the prior D starts mostly in cheap automated intrusion because agentic hacking has pushed attacking cost toward zero. Inference is needed because cheap progress, flailing, and raised cost are noisy signals of whether the attacker is still advancing or has actually been entangled. The designed adaptive policy deploys decoys and traps against an intruding agent, escalates to targeted challenges once the agent is entangled, and sustains deception that keeps the equilibrium restored when new entanglement is observed. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action, next state, previous state
C[3,type=float]         # Log-preference over o[0]=cheap intrusion progressing, o[1]=agent entangled or breaking rules, o[2]=attack cost raised
D[3,1,type=float]       # Prior over s[0]=cheap automated intrusion, s[1]=attacker entangled in deception, s[2]=tenable equilibrium restored
E[3,type=float]         # Habit prior over u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges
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

# A: noisy readout of the defensive equilibrium; columns are P(o|s) and sum to 1.
# Hidden states: s[0]=cheap automated intrusion, s[1]=attacker entangled in
# deception, s[2]=tenable equilibrium restored.
# Observations: o[0]=intrusion progressing cheaply, o[1]=agent entangled or
# breaking rules, o[2]=attack cost raised.
A={
  (0.78, 0.10, 0.08),
  (0.14, 0.72, 0.16),
  (0.08, 0.18, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=passive controls: leaves automated intrusion advancing and does not
# entangle the attacker; it sustains a restored equilibrium only weakly while
# keeping deception in place.
# Action u[1]=deploy decoys and traps: entangles a cheap automated intrusion and
# sustains a restored equilibrium by keeping traps and challenges in the field.
# Action u[2]=deploy agent challenges: converts an entangled agent into a restored
# equilibrium, but is less sustaining once equilibrium already holds.
B={
  ( (0.80, 0.18, 0.06),
    (0.14, 0.68, 0.30),
    (0.06, 0.14, 0.64) ),
  ( (0.12, 0.08, 0.03),
    (0.78, 0.58, 0.24),
    (0.10, 0.34, 0.73) ),
  ( (0.30, 0.05, 0.08),
    (0.46, 0.16, 0.36),
    (0.24, 0.79, 0.56) )
}

# C: log preferences favor raising attacker cost: o[0] cheap progress < o[1]
# agent entangled < o[2] attack cost raised.
C={(-2.4, 0.4, 2.0)}

# D: start mostly in cheap automated intrusion with attack cost near zero.
D={(0.68, 0.20, 0.12)}

# E: habit prior leans toward passive controls and decoys.
E={(0.36, 0.34, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over
# o[0]=intrusion progressing cheaply, o[1]=agent entangled or breaking rules,
# o[2]=attack cost raised, and s[0]=cheap automated intrusion,
# s[1]=attacker entangled in deception, s[2]=tenable equilibrium restored.
# Prediction: q(s') = B[u] q(s) for u in {passive controls, decoys and traps,
# agent challenges}; q(o) = A q(s').
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
# Pragmatic value of action u (expected utility of observed engagement status):
#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).
# Epistemic value of action u (expected state information gain about equilibrium s'):
#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16:
#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).
# Action selection: u_t ~ q(π). Decoys and traps are pragmatic against cheap
# intrusion, agent challenges are pragmatic against an entangled agent, and decoys
# sustain a restored equilibrium; IG rewards probes that reveal whether an agent is
# actually entangled or simply advancing.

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
gamma: 16.0

## Footer

Deception-Defense Cost Raiser v1.1 (v2 Active Inference refinement) - GNN representation of a16z Big Ideas 2027 idea M28 (Matt Gleason: "Making agentic hacking more costly").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
