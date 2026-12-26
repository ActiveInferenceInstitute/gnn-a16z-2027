# GNN Model: Design-Partner Discovery Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Design-Partner Discovery Loop

## ModelAnnotation

An illustrative 3x3x3 categorical POMDP of the design-partner-first playbook in "Build with them, not for them", where a pre-seed or seed founder chooses the next cycle of the discovery loop. Hidden state s is the product's evidence position: speculative whiteboard build (s[0]), partner-shaped learning with a committed design partner (s[1]), or validated pull with paid contracts and expansion (s[2]); observations o are noisy readouts of thin or no sign-up (o[0]), partner engagement with real documents and fast fixes (o[1]), and paid pull and expansion (o[2]). The likelihood encodes the essay's design-partner risks strongly: friendly uncommitted prospects can emit an engagement-like signal from speculative build (0.34) and free pilots can mimic paid pull (0.12); partner-shaped learning still meets declines from other prospects (0.20) and some early conversions (0.18); validated pull shows ongoing workflow requests (0.18) and occasional churn (0.12). Actions u are whiteboard building from the founder's own product vision (u[0]), co-building with a design partner (u[1]), and testing paid pull against agreed success metrics (u[2]); co-building moves speculative build into partner-shaped learning (0.78), paid-pull testing converts partner learning into validated pull (0.74) but stalls from speculative build (0.66), and vision-led building sustains validated pull against roadmap capture by the loudest partner (0.76) even though it is the old failed playbook before pull exists. C = (-2.6, 0.6, 2.4) orders o[0] < o[1] < o[2], while D = (0.66, 0.20, 0.14) starts near speculative build with meaningful uncertainty; the habit prior E = (0.48, 0.34, 0.18) leans toward the old build-first playbook, and this is an illustrative model, not an empirical forecast.

## StateSpaceBlock

# Hidden states s: s[0]=speculative whiteboard build, s[1]=partner-shaped learning, s[2]=validated pull
# Observations o: o[0]=thin or no sign-up, o[1]=partner engagement with real documents and fast fixes, o[2]=paid pull and expansion
# Actions u: u[0]=build from the whiteboard/product vision, u[1]=co-build with a design partner, u[2]=test paid pull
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

# A: strongly asymmetric P(o|s); rows are observations and columns are hidden
# states, every column sums to 1.
# Hidden states: s[0]=speculative whiteboard build, s[1]=partner-shaped learning,
# s[2]=validated pull.
# Observations: o[0]=thin or no sign-up, o[1]=partner engagement with real
# documents and fast fixes, o[2]=paid pull and expansion.
# Confusions: friendly but uncommitted prospects can emit an engagement-like
# signal from speculative build (o[1]|s0 = 0.34) and a free pilot can look like
# paid pull (o[2]|s0 = 0.12); a partner-shaped product still meets declines from
# other prospects (o[0]|s1 = 0.20) while some pilots convert early
# (o[2]|s1 = 0.18); validated pull still shows ongoing partner workflow requests
# (o[1]|s2 = 0.18) and occasional churn (o[0]|s2 = 0.12).
A={
  (0.54, 0.20, 0.06),
  (0.34, 0.62, 0.22),
  (0.12, 0.18, 0.72)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0]=build from whiteboard/product vision: guessing before a committed
# customer mostly stalls in speculative build (s0->s0 = 0.84, s0->s1 = 0.12,
# s0->s2 = 0.04); ignoring partner evidence pulls partner-shaped learning back to
# guesswork (s1->s0 = 0.58, s1->s1 = 0.32, s1->s2 = 0.10); once pull is
# validated, keeping the founder's roadmap against loud-partner capture sustains
# validated pull (s2->s2 = 0.76, s2->s1 = 0.20, s2->s0 = 0.04).
# Action u[1]=co-build with a design partner: moves speculative build into
# partner-shaped learning fast (s0->s1 = 0.78, s0->s0 = 0.10, s0->s2 = 0.12);
# partner feedback converts to some paid contracts but one-off custom work and
# friendly non-signers keep the loop in s1 (s1->s1 = 0.56, s1->s2 = 0.38,
# s1->s0 = 0.06); over-customizing to the loudest partner erodes validated pull
# toward partner-shaped work (s2->s1 = 0.60, s2->s2 = 0.34, s2->s0 = 0.06).
# Action u[2]=test paid pull: pitching prospects is a cheap market test but
# stalls from whiteboard guesses (s0->s0 = 0.66, s0->s1 = 0.24, s0->s2 = 0.10);
# converts partner-shaped learning into paid pull against agreed metrics
# (s1->s2 = 0.74, s1->s1 = 0.18, s1->s0 = 0.08); repeated selling pressure or
# procurement slog erodes validated pull back toward partner-shaped learning
# (s2->s1 = 0.62, s2->s2 = 0.28, s2->s0 = 0.10).
B={
  ( (0.84, 0.58, 0.04),
    (0.12, 0.32, 0.20),
    (0.04, 0.10, 0.76) ),
  ( (0.10, 0.06, 0.06),
    (0.78, 0.56, 0.60),
    (0.12, 0.38, 0.34) ),
  ( (0.66, 0.08, 0.10),
    (0.24, 0.18, 0.62),
    (0.10, 0.74, 0.28) )
}

# C: log preferences that favor validated pull: o0 < o1 < o2.
C={(-2.6, 0.6, 2.4)}

# D: start near speculative build with meaningful uncertainty.
D={(0.66, 0.20, 0.14)}

# E: habit prior tilted toward the old build-first playbook, with partner
# co-building as secondary habit and paid-pull testing least habitual.
E={(0.48, 0.34, 0.18)}

## Equations

# Generative model for the Design-Partner Discovery Loop:
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with s in {s0=speculative whiteboard build, s1=partner-shaped learning, s2=validated pull},
# o in {o0=thin or no sign-up, o1=partner engagement, o2=paid pull and expansion},
# u in {u0=build from whiteboard/product vision, u1=co-build with design partner, u2=test paid pull}.
# A[o, s] = P(o | s) is the noisy readout of the evidence position; B[u, s', s] = P(s' | s, u).
# 1. Prediction of next state and observation under action u:
#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).
# 2. Bayesian belief update after observing o_t following action u_{t-1}:
#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})
#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).
# 3. Pragmatic value (expected utility) of action u:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.6 q(o0 | u) + 0.6 q(o1 | u) + 2.4 q(o2 | u), with C = (-2.6, 0.6, 2.4).
# 4. Epistemic value (expected state information gain) of action u:
#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).
# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):
#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,
#    with E = (0.48, 0.34, 0.18).
# Mechanism: co-building is the move from speculative build to partner-shaped
# learning and sustains validated pull when it protects the product vision;
# testing paid pull converts partner learning into validated contracts but
# stalls from guesses and erodes pull under repeated selling pressure;
# vision-led whiteboard building is the old failed playbook before a partner
# exists yet preserves validated pull once the loudest partner threatens
# roadmap capture. Exact t=0/t=1 worked values are generated in
# evidence/worked_examples/M31.json and the manuscript table.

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

Design-Partner Discovery Loop v1.4 (v4 model redesign) - GNN representation of a16z Big Ideas 2027 idea M31 (Marcus Segal: "Build with them, not for them").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
