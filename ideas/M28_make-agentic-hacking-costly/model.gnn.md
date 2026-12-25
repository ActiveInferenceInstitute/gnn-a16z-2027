# GNN Model: Deception-Defense Cost Raiser

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Deception-Defense Cost Raiser

## ModelAnnotation

This adversarial model represents the active-defense thesis in "Making agentic hacking more costly". A security operations lead chooses countermeasures against automated agentic intrusions whose engagement state is hidden: a cheap automated intrusion advancing at machine speed (s[0]), an attacker entangled in deception (s[1]), or a tenable equilibrium restored (s[2]). Observations are cheap intrusion progress (o[0]), an agent entangled or breaking rules (o[1]), or attack cost raised (o[2]), with C = (-2.2, 0.6, 2.0) ranking restored cost above entanglement above cheap progress. The actions are passive controls (u[0]), deploy decoys and traps (u[1]), and deploy agent challenges (u[2]); passive controls (u0) serve as a deliberately dominated baseline foil that leaves cheap intrusion advancing, decays entanglement, and erodes a restored equilibrium, while decoys entangle or sustain the equilibrium and challenges convert entanglement into raised attacker cost. The prior D = (0.62, 0.22, 0.16) starts mostly in cheap automated intrusion, and the lead must infer whether the agent is still progressing or already entangled because progress, flailing, and cost signals are noisy. The designed policy deploys decoys against cheap intrusion, escalates to challenges once entanglement is credible, and returns to decoys to keep traps in the field when equilibrium is restored; no grid belief out of 231 makes passive controls neg-EFE-optimal and they never appear in the seed-0 action trace. The model is illustrative only, not a forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o|s): rows o[0]=intrusion progressing cheaply, o[1]=agent entangled or breaking rules, o[2]=attack cost raised; cols s[0]=cheap automated intrusion, s[1]=attacker entangled in deception, s[2]=tenable equilibrium restored
B[3,3,3,type=float]     # Transition tensor P(s'|s,u): action slices u[0]=passive controls (illustrative foil), u[1]=deploy decoys and traps, u[2]=deploy agent challenges; rows s'[0..2], cols s[0..2]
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

# A: noisy likelihood P(o|s); rows are observations and columns are hidden states,
# every column sums to 1.
# Hidden states: s[0]=cheap automated intrusion, s[1]=attacker entangled in
# deception, s[2]=tenable equilibrium restored.
# Observations: o[0]=intrusion progressing cheaply, o[1]=agent entangled or
# breaking rules, o[2]=attack cost raised.
A={
  (0.70, 0.26, 0.08),
  (0.22, 0.58, 0.30),
  (0.08, 0.16, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=passive controls (deliberate illustrative foil): leaves cheap
# intrusion advancing (s0->s0 = 0.78), lets an entangled agent escape
# (s1->s0 = 0.40, s1->s1 = 0.46), and erodes a restored equilibrium
# (s2->s0 = 0.28, s2->s1 = 0.32, s2->s2 = 0.40).
# Action u[1]=deploy decoys and traps: entangles cheap intrusion
# (s0->s1 = 0.58), keeps an entangled agent engaged (s1->s1 = 0.58) without
# converting it, and sustains a restored equilibrium with traps in the field
# (s2->s2 = 0.64).
# Action u[2]=deploy agent challenges: mostly misses a cheap intrusion that has
# not been decoyed (s0->s0 = 0.58), converts entanglement into raised cost
# (s1->s2 = 0.58), and is less sustaining once equilibrium already holds
# (s2->s1 = 0.38, s2->s2 = 0.38, s2->s0 = 0.24).
B={
  ( (0.78, 0.40, 0.28),
    (0.14, 0.46, 0.32),
    (0.08, 0.14, 0.40) ),
  ( (0.28, 0.30, 0.14),
    (0.58, 0.58, 0.22),
    (0.14, 0.12, 0.64) ),
  ( (0.58, 0.14, 0.24),
    (0.28, 0.28, 0.38),
    (0.14, 0.58, 0.38) )
}

# C: log preferences favor raising attacker cost: o[0] cheap progress < o[1]
# agent entangled < o[2] attack cost raised.
C={(-2.2, 0.6, 2.0)}

# D: start mostly in cheap automated intrusion (0.62), with 0.22 entangled and
# 0.16 restored.
D={(0.62, 0.22, 0.16)}

# E: habit prior leans slightly toward passive controls and decoys.
E={(0.36, 0.34, 0.30)}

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
# Pragmatic value with C = (-2.2, 0.6, 2.0) substituted:
#   EU(u) = -2.2 q(o0|u) + 0.6 q(o1|u) + 2.0 q(o2|u).
# Epistemic value (expected state information gain):
#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u).
# Policy posterior with gamma = 16 and E = (0.36, 0.34, 0.30):
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).
# Worked seed-0 t=0 step after observing o[1]=agent entangled or breaking rules
# and q(s)=(0.437, 0.409, 0.154):
#   u0 passive:   EU=-0.464, IG=0.186, neg-EFE=-0.278, q(pi)=0.000
#   u1 decoys:    EU=-0.023, IG=0.179, neg-EFE= 0.156, q(pi)=0.153
#   u2 challenges: EU=0.038, IG=0.232, neg-EFE= 0.271, q(pi)=0.847
# Across a 21x21 belief-simplex grid, u0 passive is neg-EFE-optimal on 0/231
# points (though it is IG-maximal on 56/231 by leaving the attacker unprobed),
# u1 decoys on 128/231 (IG-maximal on 0/231), and u2 challenges on 103/231
# (IG-maximal on 175/231, mean IG 0.219 vs 0.187 for decoys and 0.197 for
# passive). Decoys are primarily the pragmatic entangler, not the
# information-maximizing probe.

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

Deception-Defense Cost Raiser v1.2 (v3 Active Inference remediation) - GNN representation of a16z Big Ideas 2027 idea M28 (Matt Gleason: "Making agentic hacking more costly").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
