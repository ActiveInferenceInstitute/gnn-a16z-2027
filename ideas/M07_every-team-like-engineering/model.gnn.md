# GNN Model: Goal-to-Experiment Business Loop

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Goal-to-Experiment Business Loop

## ModelAnnotation

An experiment-orchestrating agent, or the business experiment system guiding it, chooses how to spend the next unit of effort on a measurable business goal: simulate candidates (u0), run a small live pilot (u1), or scale a validated move (u2). Hidden states are s0 off-target and uncalibrated, s1 a promising candidate under live test, and s2 a validated outcome. Observations are noisy experiment evidence: o0 a prediction-reality gap, o1 a promising but unconfirmed signal, and o2 validated goal progress; o1 is the least diagnostic readout because simulated buyers produce promising signals at s0 (0.40) and small live pilots produce them at s1 (0.68), while validated-looking o2 remains rare off target. Preferences C = (-2.10, -0.25, 2.30) rank o2 above o1 above o0; prior D = (0.50, 0.34, 0.16) spreads mass across uncalibrated hypotheses and candidates already under test, and habit E = (0.46, 0.32, 0.22) tilts toward cheap simulation. Transitions encode the essay's loop: simulation searches broadly from s0 (moving to promising s1 with 0.64) but is uncalibrated against live buyers, a small live pilot validates a candidate from s1 but exposes customers and disrupts a validated rollout, and scaling a validated move with an audit record holds s2 while calibration drift pulls it back. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or business-outcome model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome
s_prime[3,1,type=float] # Predicted next-state belief over the same three experiment states
o[3,1,type=int]         # Observation: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress
u[1,type=int]           # Action: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move
π[3,type=float]         # Policy over u[0..2]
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

# A[o,s] = P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# Experiment readouts are optimism-prone: s0 emits o1 0.40 because simulations
# and uncalibrated hypotheses look promising, leaking o2 only 0.06; s1 emits
# o1 0.68 with o0 0.24 and only o2 0.08 because small live audiences mostly give
# promising but unconfirmed signals; s2 emits o2 0.62 with o1 0.28 and o0 0.10.
# Rows: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress.
# Columns: s[0]=off-target/uncalibrated, s[1]=promising under live test, s[2]=validated outcome.
A={
  (0.54, 0.24, 0.10),
  (0.40, 0.68, 0.28),
  (0.06, 0.08, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = simulate candidates: broad cheap search from s0 (s1 0.64,
#   s0 0.26, s2 0.10); from s1 simulation narrows but is uncalibrated against
#   live outcomes (s1 0.50, s2 0.30, s0 0.20); at s2 simulating instead of
#   scaling drifts validated momentum back (s1 0.44, s2 0.42, s0 0.14).
# Action u[1] = small live pilot: costly and noisy before calibration at s0
#   (s0 0.60, s1 0.30, s2 0.10); from s1 it compares predicted with actual
#   outcomes on a small audience and validates the candidate (s2 0.60, s1 0.32,
#   s0 0.08); at s2 re-piloting exposes customers and disrupts rollout
#   (s1 0.44, s2 0.46, s0 0.10).
# Action u[2] = scale validated move: premature from s0 (s0 0.72, s1 0.20,
#   s2 0.08); from s1 scaling before validation risks budget and customers
#   (s2 0.40, s1 0.40, s0 0.20); at s2 rolling out and recording the decision
#   holds validated progress (s2 0.74, s1 0.18, s0 0.08).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.26, 0.20, 0.14),
    (0.64, 0.50, 0.44),
    (0.10, 0.30, 0.42) ),
  ( (0.60, 0.08, 0.10),
    (0.30, 0.32, 0.44),
    (0.10, 0.60, 0.46) ),
  ( (0.72, 0.20, 0.08),
    (0.20, 0.40, 0.18),
    (0.08, 0.40, 0.74) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; a prediction-reality gap is
# heavily penalized, a promising unconfirmed signal is mildly negative, and
# validated goal progress carries the large positive payoff.
C={(-2.10, -0.25, 2.30)}

# D: a new goal starts mixed across uncalibrated hypotheses and candidates already
# under live test, with smaller mass on validated outcomes.
D={(0.50, 0.34, 0.16)}

# E: habit prior tilts toward cheap simulation, the lowest-cost way to try ideas.
E={(0.46, 0.32, 0.22)}

## Equations

# Generative model over the goal-to-experiment business loop:
#   s_t in {s0 off-target/uncalibrated, s1 promising under live test, s2 validated outcome}
#   o_t in {o0 prediction-reality gap, o1 promising unconfirmed signal, o2 validated goal progress}
#   u_t in {u0 simulate candidates, u1 small live pilot, u2 scale validated move}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    Simulation u0 is the cheap broad search out of s0 (moving to promising s1
#    with 0.64), a small live pilot u1 validates the promising candidate from s1
#    by comparing predicted and actual outcomes, and scaling u2 with an audit
#    record holds validated progress at s2.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Because s0 emits the promising-signal readout o1 0.40 and s1 emits o2 only
#    0.08, promising results are common but validated progress remains rare.
#
# 3. Pragmatic term, expected utility of validated goal progress with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -2.10 q(o0 | u) - 0.25 q(o1 | u) + 2.30 q(o2 | u).
#    Measured progress closes the goal gap; a prediction-reality gap is heavily penalized.
#
# 4. Epistemic term, expected state information gain about validation status:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Transitions that separate uncalibrated, live-tested, and
#    validated states reveal whether a promising signal reflects real progress.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.46, 0.32, 0.22), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so an off-target belief favors simulation u0, a
# promising-under-test belief favors a small live pilot u1, and a validated
# belief favors scaling with a decision record u2. Exact t=0/t=1 worked values
# are generated from these committed parameters in evidence/worked_examples/M07.json
# and the manuscript table, not hand-copied here.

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

Goal-to-Experiment Business Loop v5 - GNN representation of a16z Big Ideas 2027 idea M07 (Seema Amble, Apps: "Every team operates like engineering").
v5.0.0 scholarship enrichment: simulation from off-target states now searches a broader option space before live validation, reflecting the essay's claim that agents can explore far more ideas cheaply.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
