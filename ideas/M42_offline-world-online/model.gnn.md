# GNN Model: Conversational Offline Marketplace

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Conversational Offline Marketplace

## ModelAnnotation

An AI procurement agent acting for a customer chooses whether to require formal vendor onboarding, contact vendors on their existing channels, or coordinate a purchase, while the true state of an offline transaction is hidden. State s[0] is offline unlisted supply with prices and availability locked in conversations, s[1] is a conversational quote in progress across email, SMS, or phone, and s[2] is a coordinated offline purchase using the tools the vendor already has. Observations o[0] (unlisted or stalled response), o[1] (quote and availability gathered), and o[2] (purchase completed with an offline vendor) are noisy because a slow vendor can look unwilling and a promising quote can still fail to close. Actions u[0] require formal onboarding, u[1] contact on existing channels, and u[2] coordinate the purchase; C prefers o[2] over o[1] over o[0], and D starts mostly unlisted while allowing that some vendor conversations may already be underway. B is state-contingent: demanding onboarding leaves offline vendors stuck, contacting existing channels is the informative route into conversational quoting, and coordinating can close a gathered quote, though follow-up is often needed, while coordinating an uncontacted vendor stalls. The intended policy is to contact vendors while availability is unknown, coordinate once a quote is in hand, and return to contacting if a purchase stalls. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of offline-commerce adoption.

## StateSpaceBlock

A[3,3,type=float]      # A[o,s]=P(o|s); o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed; s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase
B[3,3,3,type=float]    # B[u,next,prev]; u[0]=require onboarding, u[1]=contact existing channels, u[2]=coordinate purchase
C[3,type=float]        # Log preferences C[o]: o[0] < o[1] < o[2], completed offline purchase most preferred
D[3,1,type=float]      # Prior D[s]: s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase
E[3,type=float]        # Habit prior E[u] over u[0]=onboarding, u[1]=contact, u[2]=coordinate
s[3,1,type=float]      # Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]        # Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed
u[1,type=int]          # Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate
π[3,type=float]        # Policy posterior over u[0], u[1], u[2]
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

# A: P(o | s); rows are observations o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed;
# columns are hidden states s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase. Every column sums to 1.
A={
  (0.73, 0.15, 0.04),
  (0.22, 0.67, 0.16),
  (0.05, 0.18, 0.80)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0]=offline unlisted, s[1]=conversational quote, s[2]=coordinated purchase,
# and columns are previous states; every column sums to 1.
# Action 0 = require formal onboarding, action 1 = contact on existing channels, action 2 = coordinate purchase.
B={
  ( (0.78, 0.55, 0.45),
    (0.17, 0.35, 0.35),
    (0.05, 0.10, 0.20) ),
  ( (0.30, 0.08, 0.04),
    (0.58, 0.60, 0.30),
    (0.12, 0.32, 0.66) ),
  ( (0.55, 0.32, 0.03),
    (0.32, 0.48, 0.10),
    (0.13, 0.20, 0.87) )
}

# C: log preferences that favor a completed offline purchase: o0 < o1 < o2.
C={(-2.2, 0.50, 2.2)}

# D: start in the offline unlisted state, since much of the economy never onboarded,
# with some chance that a vendor conversation is already in progress.
D={(0.76, 0.18, 0.06)}

# E: habit prior favors requiring formal onboarding as past marketplaces did.
E={(0.48, 0.32, 0.20)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# Prediction from the current belief q(s):
#   q(s') = B[u] q(s)          for u in {require onboarding, contact, coordinate}
#   q(o)  = A q(s')
#
# Bayesian belief update after observing o_t following u_{t-1}:
#   q(s_t) proportional to A[o_t, :] .* (B[u_{t-1}] q(s_{t-1}))
#
# Pragmatic value, expected utility of action u:
#   EU(u) = sum_o q(o | u) C[o]
#
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u))
#
# One-step negative expected free energy (PyMDP 1.0 convention):
#   neg-EFE(u) = EU(u) + IG(u)
#
# Policy posterior and action selection with gamma = 16:
#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u));  u_t ~ q(pi)
#
# Interpretation for this idea: contacting vendors on their existing channels is the
# epistemically useful action that turns unlisted supply into comparable quotes,
# while C makes a completed offline purchase the pragmatic target. Coordinating is
# pragmatic mainly once a quote exists; coordinating an uncontacted vendor stalls.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=14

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
num_timesteps: 14
gamma: 16.0

## Footer

Conversational Offline Marketplace v2 - GNN representation of a16z Big Ideas 2027 idea M42 (Kenan Saleh, Speedrun: "AI will bring the rest of the offline world online").
Refined for the v2 Active Inference pass with semantics-named state/observation/action comments, state-contingent transitions, model-specific equations, and an explicit active-inference reading.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
