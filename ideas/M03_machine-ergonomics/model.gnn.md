# GNN Model: Machine-Ergonomic Factory Retrofitter

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Machine-Ergonomic Factory Retrofitter

## ModelAnnotation

A factory operations lead chooses the next retrofit lever: instrument the plant for machine-readable data collection (u0), redesign layouts and tools for human-machine teaming cells (u1), or encode production logic for model training and fleet management (u2). Hidden states are s0 a human-ergonomic legacy plant, s1 an instrumented human-machine teaming plant, and s2 a machine-ergonomic cellular plant. Observations are noisy plant readouts: o0 human-centric friction, o1 partial instrumentation and teaming, and o2 machine-ergonomic readiness, where s1 leaks heavily into o2 and s2 into o1 because local readiness pockets coexist with legacy or partially team-based cells. Preferences C = (-1.55, 0.25, 1.35) rank o2 above o1 above o0; prior D = (0.60, 0.28, 0.12) starts mostly legacy with meaningful retrofit already underway, and habit E = (0.31, 0.41, 0.28) tilts toward the human-machine teaming story. Transitions encode the essay's sequencing: instrumentation first makes a legacy plant legible, sensor placement optimized for RL and simulation deepens partial teaming toward readiness but reworking mature sensors disturbs working cells, teaming redesign converts instrumentation into cellular readiness while disturbing working cells at s2, and encoded production logic holds readiness once cells exist. This is an illustrative 3x3x3 categorical POMDP, not an empirical factory model.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: u[action], next state, previous state
C[3,type=float]         # Log-preference over observations o[0..2]
D[3,1,type=float]       # Prior over initial hidden states s[0..2]
E[3,type=float]         # Habit prior over actions u[0..2]
s[3,1,type=float]       # Belief: s[0]=human-ergonomic legacy plant, s[1]=instrumented human-machine teaming plant, s[2]=machine-ergonomic cellular plant
s_prime[3,1,type=float] # Predicted next-state belief over the same three readiness states
o[3,1,type=int]         # Observation: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=machine-ergonomic readiness
u[1,type=int]           # Action: u[0]=instrument for data collection, u[1]=redesign for human-machine teaming, u[2]=encode production logic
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
# Readiness readouts are deliberately confusable between partial teaming and full
# machine ergonomics: s1 emits o2 0.42 (instrumented cells look ready locally)
# and s2 still emits o1 0.28 (readiness is uneven across the plant). Legacy s0
# emits o0 0.80 with only 0.14 o1 and 0.06 o2 leakage.
# Rows: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=machine-ergonomic readiness.
# Columns: s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant.
A={
  (0.80, 0.08, 0.05),
  (0.14, 0.50, 0.28),
  (0.06, 0.42, 0.67)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s[0..2] and columns are previous states s[0..2]; every
# column sums to 1.
# Action u[0] = instrument for data collection: from s0 it makes the legacy
#   plant legible (s1 0.48, s0 0.42, s2 0.10); from s1 sensor coverage optimized
#   for RL/simulation tightens partial teaming toward readiness (s2 0.38,
#   s1 0.54, s0 0.08); at s2 reworking sensor placement disturbs working cells
#   more (s2 0.56, s1 0.38, s0 0.06).
# Action u[1] = redesign for human-machine teaming: premature cellular redesign
#   in a legacy plant disrupts production while adding little data (s0 0.68,
#   s1 0.24, s2 0.08); from s1 it converts instrumentation into cellular teaming
#   (s2 0.58, s1 0.34, s0 0.08); at s2 further layout disruption slips back to
#   partial teaming (s1 0.46, s2 0.44, s0 0.10).
# Action u[2] = encode production logic: premature from s0 because process
#   knowledge is not yet captured (s0 0.82, s1 0.14, s2 0.04); from s1 it
#   embeds captured knowledge and fleet-management logic (s2 0.52, s1 0.42,
#   s0 0.06); at s2 it holds machine-ergonomic readiness with more slippage to
#   partial teaming (s2 0.56, s1 0.38, s0 0.06).
# Rows: next s[0], s[1], s[2]. Columns: previous s[0], s[1], s[2].
B={
  ( (0.42, 0.08, 0.06),
    (0.48, 0.54, 0.38),
    (0.10, 0.38, 0.56) ),
  ( (0.68, 0.08, 0.10),
    (0.24, 0.34, 0.46),
    (0.08, 0.58, 0.44) ),
  ( (0.82, 0.06, 0.06),
    (0.14, 0.42, 0.38),
    (0.04, 0.52, 0.56) )
}

# C: log preferences ordered o[0] < o[1] < o[2]; human-centric friction is
# penalized, partial instrumentation and teaming is mildly valued, and
# machine-ergonomic readiness carries the main payoff.
C={(-1.55, 0.25, 1.35)}

# D: existing factories were built around human operators, so the plant starts
# mostly legacy with meaningful chance instrumentation or teaming has begun.
D={(0.60, 0.28, 0.12)}

# E: habit prior tilts toward teaming redesign, the visible human-machine story.
E={(0.31, 0.41, 0.28)}

## Equations

# Generative model over the factory retrofit:
#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}
#   o_t in {o0 human-centric friction, o1 partial instrumentation/teaming, o2 machine-ergonomic readiness}
#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}
# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# with A[o,s] = P(o | s) (rows o, columns s) and
# B[u, s_next, s_prev] = P(s_next | s_prev, u).
#
# 1. Prediction under action u:
#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).
#    Instrumentation u0 is the entry lever from legacy s0 and, with sensor
#    placement optimized for RL/simulation, also tightens partial teaming s1
#    toward readiness s2 while reworking sensors disturbs mature cells; teaming
#    redesign u1 converts partial readiness into cellular s2 but can disturb
#    working cells at s2; encoding u2 holds readiness once process knowledge exists.
#
# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):
#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )
#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).
#    Because s1 reads as o2 0.42 and s2 reads as o1 0.28, readiness must be
#    inferred from repeated observations and the effect of the chosen lever.
#
# 3. Pragmatic term, expected utility of machine-ergonomic readiness with C substituted:
#    EU(u) = sum_o q(o | u) C[o]
#          = -1.55 q(o0 | u) + 0.25 q(o1 | u) + 1.35 q(o2 | u).
#    A wired plant that machines cannot actually work in earns only partial value.
#
# 4. Epistemic term, expected state information gain about plant readiness:
#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),
#    with 0 log 0 = 0. Levers whose transitions spread probability across legacy,
#    teaming, and cellular states generate more information about where the plant stands.
#
# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):
#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.
#    With precision gamma = 16, habit E = (0.31, 0.41, 0.28), and u_t sampled
#    from the policy posterior:
#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).
#
# The structure is designed so a legacy belief favors instrumentation u0, a
# partial instrumentation/teaming belief favors teaming redesign u1, and a
# cellular belief favors encoding production logic u2. Exact t=0/t=1 worked values
# are generated from these committed parameters in evidence/worked_examples/M03.json
# and the manuscript table, not hand-copied here.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=16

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
num_timesteps: 16

## Footer

Machine-Ergonomic Factory Retrofitter v5 - GNN representation of a16z Big Ideas 2027 idea M03 (Will Bitsky, American Dynamism: "Machine ergonomics").
v5.0.0 scholarship enrichment: sensor instrumentation now tightens partial teaming toward readiness when optimized for RL/simulation, and reworking mature sensors causes stronger cell disturbance.
Illustrative 3x3x3 categorical POMDP; not an empirical factory model.

## Signature

pending
