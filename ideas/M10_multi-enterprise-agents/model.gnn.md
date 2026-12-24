# GNN Model: Verifiable Cross-Enterprise Delegation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Verifiable Cross-Enterprise Delegation

## ModelAnnotation

A compact categorical Active Inference model of the verifiable-delegation thesis in "Unlocking multi-enterprise agents", in which the decision maker is the receiving enterprise's authorization gate, enforcing customer-granted policy, deciding how to handle an inbound cross-enterprise agent action request. Hidden state s tracks the status of the presented authority: invalid or revoked (s0), ambiguous or partial (s1), or verifiably authorized within limits (s2). Observations o are noisy verification outcomes—verification failure (o0), a partial or ambiguous credential (o1), and valid delegation (o2)—and actions u are deny or require manual approval (u0), accept self-reported authority (u1), and verify signed delegation and enforce limits (u2). The preference vector C favors valid verifiable delegation (o2 > o1 > o0), and D starts with substantial mass on invalid and ambiguous authority. This is a coarse illustrative decision architecture, not an empirical forecast or a security guarantee.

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

# A: noisy readout of authority verification status; columns are P(o | s) and sum to 1.
A={
  (0.82, 0.14, 0.03),
  (0.13, 0.70, 0.09),
  (0.05, 0.16, 0.88)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = deny or require manual approval, action 1 = accept self-reported authority, action 2 = verify signed delegation and enforce limits.
B={
  ( (0.70, 0.12, 0.10),
    (0.20, 0.58, 0.20),
    (0.10, 0.30, 0.70) ),
  ( (0.72, 0.28, 0.06),
    (0.18, 0.52, 0.14),
    (0.10, 0.20, 0.80) ),
  ( (0.82, 0.04, 0.01),
    (0.12, 0.24, 0.05),
    (0.06, 0.72, 0.94) )
}

# C: log preferences that favor valid verifiable delegation: o0 < o1 < o2.
C={(-2.3, -0.2, 2.5)}

# D: start with substantial mass on invalid and ambiguous authority.
D={(0.48, 0.34, 0.18)}

# E: habit prior tilts toward denying or escalating to manual approval.
E={(0.40, 0.30, 0.30)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).
# Here B makes verification the strongest route from partial authority to valid delegation, keeps invalid authority blocked, and makes accepting self-reported claims leave ambiguity unverified.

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

Verifiable Cross-Enterprise Delegation v1 - GNN representation of a16z Big Ideas 2027 idea M10 (Christian Crowley, Frontier: "Unlocking multi-enterprise agents").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
