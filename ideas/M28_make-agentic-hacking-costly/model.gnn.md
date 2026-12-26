# GNN Model: Deception-Defense Cost Raiser

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Deception-Defense Cost Raiser

## ModelAnnotation

This adversarial model represents the active-defense thesis in "Making agentic hacking more costly". A security operations lead chooses countermeasures against automated agentic intrusions whose engagement state is hidden: a cheap automated intrusion advancing at machine speed (s[0]), an attacker entangled in deception (s[1]), or a tenable equilibrium restored (s[2]). Observations are cheap intrusion progress (o[0]), an agent entangled or breaking rules (o[1]), and attack cost raised (o[2]); because hacking agents are chaotic and break rules even when unobstructed, rule-breaking appears strongly in cheap intrusion (0.38) as well as entanglement, and entangled agents stumble into costly dead ends that mimic raised cost (0.20). With C = (-2.6, 0.5, 2.2), raised attacker cost above entanglement above cheap progress, the actions are passive controls (u[0]), deploy decoys and traps (u[1]), and deploy agent challenges (u[2]); decoys strongly entangle cheap intrusion (0.80), challenges convert entanglement into raised cost (0.76) but backfire sharply against un-decoyed intrusion because obstruction provokes forbidden shortcuts (s0->s0 = 0.80), and passive controls lock in a restored equilibrium (s2->s2 = 0.82) while failing against cheap or entangled attackers. The prior D = (0.72, 0.18, 0.10) starts mostly in cheap automated intrusion, and the habit prior E = (0.50, 0.32, 0.18) reflects a conventional SOC's reliance on passive controls; the model is illustrative only, not a forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=intrusion progressing cheaply, o[1]=agent entangled or breaking rules, o[2]=attack cost raised; cols s[0]=cheap automated intrusion, s[1]=attacker entangled in deception, s[2]=tenable equilibrium restored
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=passive controls, u[1]=deploy decoys and traps, u[2]=deploy agent challenges; rows s'[0..2], cols s[0..2]
C[3,type=float]         # Log-preference over observations o[0]=cheap progress, o[1]=agent entangled/breaking rules, o[2]=attack cost raised
D[3,1,type=float]       # Prior over hidden states s[0]=cheap automated intrusion, s[1]=attacker entangled, s[2]=tenable equilibrium restored
E[3,type=float]         # Habit prior over actions u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges
s[3,1,type=float]       # Current hidden-state belief over s[0..2]
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2]
o[3,1,type=int]         # Observation index o[0]=cheap progress, o[1]=entangled/rule-breaking, o[2]=cost raised
u[1,type=int]           # Chosen action index u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges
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

# A: strongly asymmetric P(o|s); rows are observations and columns are hidden
# states, every column sums to 1.
# Hidden states: s[0]=cheap automated intrusion, s[1]=attacker entangled in
# deception, s[2]=tenable equilibrium restored.
# Observations: o[0]=intrusion progressing cheaply, o[1]=agent entangled or
# breaking rules, o[2]=attack cost raised.
# Confusions: chaotic agents break rules even before deception
# (o[1]|s0 = 0.38) and sometimes stumble into a costly dead end
# (o[2]|s0 = 0.12); an entangled agent still makes cheap progress sometimes
# (o[0]|s1 = 0.12) and hits trap-like costs that mimic raised cost
# (o[2]|s1 = 0.20); a restored equilibrium leaves residual entangled agents
# (o[1]|s2 = 0.20) and rare progress (o[0]|s2 = 0.04).
A={
  (0.50, 0.12, 0.04),
  (0.38, 0.68, 0.20),
  (0.12, 0.20, 0.76)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=passive controls: cannot keep pace with machine-speed intrusion
# (s0->s0 = 0.88), lets an entangled agent escape back to cheap progress
# (s1->s0 = 0.68, s1->s1 = 0.24, s1->s2 = 0.08), but locks in a restored
# equilibrium through hardening and monitoring (s2->s2 = 0.82, s2->s1 = 0.14,
# s2->s0 = 0.04).
# Action u[1]=deploy decoys and traps: strongly entangles cheap intrusion
# (s0->s1 = 0.80, s0->s0 = 0.10, s0->s2 = 0.10), holds an entangled agent in
# place without converting it (s1->s1 = 0.76, s1->s2 = 0.18, s1->s0 = 0.06),
# and over-deployment or signature learning erodes a restored equilibrium
# (s2->s2 = 0.44, s2->s1 = 0.40, s2->s0 = 0.16).
# Action u[2]=deploy agent challenges: backfires sharply against un-decoyed
# cheap intrusion because obstruction provokes destructive shortcuts
# (s0->s0 = 0.80, s0->s1 = 0.14, s0->s2 = 0.06); converts entanglement into
# raised cost (s1->s2 = 0.76, s1->s1 = 0.18, s1->s0 = 0.06); repeated
# challenges are adapted to or too costly to sustain once equilibrium holds
# (s2->s2 = 0.34, s2->s1 = 0.46, s2->s0 = 0.20).
B={
  ( (0.88, 0.68, 0.04),
    (0.08, 0.24, 0.14),
    (0.04, 0.08, 0.82) ),
  ( (0.10, 0.06, 0.16),
    (0.80, 0.76, 0.40),
    (0.10, 0.18, 0.44) ),
  ( (0.80, 0.06, 0.20),
    (0.14, 0.18, 0.46),
    (0.06, 0.76, 0.34) )
}

# C: log preferences favor raising attacker cost: o[0] cheap progress < o[1]
# agent entangled < o[2] attack cost raised.
C={(-2.6, 0.5, 2.2)}

# D: start mostly in cheap automated intrusion (0.72), with 0.18 entangled and
# 0.10 restored.
D={(0.72, 0.18, 0.10)}

# E: habit prior leans toward passive controls as the conventional SOC posture.
E={(0.50, 0.32, 0.18)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over
# o[0]=cheap progress, o[1]=agent entangled or breaking rules, o[2]=attack cost
# raised, for s[0]=cheap automated intrusion, s[1]=attacker entangled in
# deception, s[2]=tenable equilibrium restored.
# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and
# q(o|u) = sum_s' A[o,s'] q(s'|u).
# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].
# Bayesian belief update after observing o_t:
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).
# Pragmatic value with C = (-2.6, 0.5, 2.2) substituted:
#   EU(u) = -2.6 q(o0|u) + 0.5 q(o1|u) + 2.2 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.50, 0.32, 0.18):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Mechanism: decoys strongly entangle cheap intrusion, challenges convert
# entanglement into raised cost but backfire sharply against un-decoyed
# intrusion, and passive controls lock in a restored equilibrium once active
# defense has raised cost. Exact t=0/t=1 worked values are generated in
# evidence/worked_examples/M28.json and the manuscript table.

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

Deception-Defense Cost Raiser v1.4 (v4 model redesign) - GNN representation of a16z Big Ideas 2027 idea M28 (Matt Gleason: "Making agentic hacking more costly").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
