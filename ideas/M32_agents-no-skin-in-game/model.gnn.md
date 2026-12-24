# GNN Model: Accountable-Cofounder Escalation

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Accountable-Cofounder Escalation

## ModelAnnotation

A compact categorical Active Inference model of the accountability thesis in "Your agents don’t have skin in the game". The decision maker is a solo founder deciding how to pressure-test a consequential assumption or avoidant decision when AI agents can execute but have no stake in the outcome. Hidden state s tracks the accountability status of the decision: unchecked assumption or avoidance (s0), accountable challenge engaged by a trusted human counterpart (s1), or shared-consequence commitment (s2). Observations o are noisy readouts of that status: stake-free agreement or avoidance (o0), a trusted objection raised (o1), and a shared decision with stakes (o2). Actions u are ask the agent (u0), consult an accountable counterpart such as an involved investor, founder peer, or equity-holding early hire (u1), and bind a counterpart into the outcome with real stakes and room to disagree (u2). The preference vector C favors shared-consequence commitment over trusted objection over stake-free agreement, and D starts with most mass on the unchecked-assumption state. The model is an illustrative decision architecture, not an empirical forecast for any founder or company.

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

# A: noisy readout of the accountability state; columns are P(o | s) and sum to 1.
A={
  (0.84, 0.14, 0.04),
  (0.12, 0.72, 0.15),
  (0.04, 0.14, 0.81)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states and columns are previous states; every column sums to 1.
# Action 0 = ask the agent, action 1 = consult an accountable counterpart, action 2 = bind a counterpart into the outcome.
B={
  ( (0.85, 0.45, 0.18),
    (0.11, 0.45, 0.37),
    (0.04, 0.10, 0.45) ),
  ( (0.22, 0.06, 0.04),
    (0.65, 0.64, 0.41),
    (0.13, 0.30, 0.55) ),
  ( (0.20, 0.03, 0.02),
    (0.38, 0.27, 0.18),
    (0.42, 0.70, 0.80) )
}

# C: log preferences that favor shared-consequence commitment: o0 < o1 < o2.
C={(-2.6, 0.4, 2.2)}

# D: start with most mass on the unchecked-assumption state.
D={(0.72, 0.19, 0.09)}

# E: habit prior tilted toward asking agents first.
E={(0.55, 0.30, 0.15)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t)
# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).
# Here B encodes the accountability escalation ladder: asking the agent alone (u0) stays with or regresses to unchecked assumptions, consulting a counterpart (u1) moves toward accountable challenge, and binding a counterpart into the outcome (u2) reaches shared-consequence commitment.
# Belief update: q(s_t) = sigma(log(A^T o_t) + log E_{q(s_{t-1})} B[:, s_{t-1}, u_{t-1}]).
# Policy posterior: q(pi) = sigma(-G(pi)), where G(pi) is expected free energy.
# Action selection: u_t ~ q(pi).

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

Accountable-Cofounder Escalation v1 - GNN representation of a16z Big Ideas 2027 idea M32 (Emily Bennett: "Your agents don’t have skin in the game").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
