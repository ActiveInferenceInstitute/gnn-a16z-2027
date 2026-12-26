# GNN Model: Media-Cycle Position Tracker

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Media-Cycle Position Tracker

## ModelAnnotation

A media creator or programming lead standing in for the actors in the essay's media-cycle prediction chooses how to position a format: ride the current format (u[0]), explain and democratize it (u[1]), or recycle an old form and pioneer the next cycle (u[2]) while the cycle position is hidden. Hidden states are an emerging format s[0], the cycle apex s[1] of saturation and explainers, and democratized-and-renewed media s[2] where dead mythologies make the format accessible and old forms become new again; observations o[0] novelty, o[1] apex saturation, and o[2] democratization-and-renewal are noisy because a renewed format looks novel again, familiarity can read as saturation, and a recycled form emits mixed novelty/renewal cues. In this v5 refinement C=(-1.2, -2.0, 2.8) sharpens stakes so apex saturation is clearly worst while democratized renewal is strongly preferred, and explaining an emerging format accelerates saturation (s1 0.50, s2 0.30, s0 0.20) while over-explaining renewal pushes back to saturation (s1 0.50, s2 0.40, s0 0.10). D=(0.14, 0.70, 0.16) puts most mass on the apex because the essay predicts 2027 marks the apex of the current cycle, and E=(0.46, 0.28, 0.26) reflects the herd habit of riding the current format. B gives each move a cycle-specific side effect: riding grows emerging formats to apex, locks in saturation, and re-saturates renewal; explaining converts apex saturation into renewal but accelerates saturation when applied too early or too late; recycling/pioneering sustains renewal and seeds a new emerging cycle but is early from emerging or apex states. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=novelty signal, o[1]=apex saturation signal, o[2]=democratization and renewal signal; s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-1.2, -2.0, 2.8)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.14, 0.7, 0.16)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.46, 0.28, 0.26)
s[3,1,type=float]       # Current belief q(s): s[0]=emerging format (new, scarce, mythologized, not yet explained or imitated); s[1]=cycle apex (saturated, timeline-ever-present, explainers and how-to guides everywhere); s[2]=democratized and renewed (mythologies dead, accessible; old forms recycled or next cycle)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=novelty signal (format feels scarce, sacred, ivory-tower, or newly revived); o[1]=apex saturation signal (format everywhere on timeline, hackneyed, explained to death); o[2]=democratization and renewal signal (familiar accessible format; old forms feel new again)
u[1,type=int]           # Chosen action: u[0]=ride current format (grows emerging to apex; lock-in at apex; re-saturates renewed); u[1]=explain and democratize (converts apex to renewal; accelerates saturation from emerging; over-explains renewed); u[2]=recycle and pioneer (sustains renewal and seeds next cycle; too early from emerging or apex)
π[3,type=float]         # Policy posterior over actions u[0], u[1], u[2]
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Cycle-specific asymmetries:
#   emerging s0 emits novelty o0 0.72 but early curiosity can sound like renewal o2 0.16 and imitation like saturation o1 0.12;
#   apex s1 is easy to recognize via saturation o1 0.82, yet ubiquity can feel successful/renewed o2 0.10 and novel o0 0.08;
#   renewed s2 emits renewal o2 0.60, but revived old forms look novel o0 0.24 and familiarity reads as saturation o1 0.16.
A={
  (0.72, 0.08, 0.24),
  (0.12, 0.82, 0.16),
  (0.16, 0.10, 0.60)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 ride current format: grows emerging s0 toward apex s1 0.64 (s0 0.24, s2 0.12); locks in apex saturation
#   from s1 (s1 0.78, s0 0.12, s2 0.10); re-saturates renewed work from s2 -> s1 0.56 (s2 0.34, s0 0.10).
# u1 explain and democratize (v5 refinement): premature from emerging s0 accelerates saturation s1 0.50
#   (s0 0.20, s2 0.30); converts apex saturation s1 into democratized renewal s2 0.64 (s1 0.28, s0 0.08);
#   over-explains renewed s2 back toward saturation s1 0.50 (s2 0.40, s0 0.10).
# u2 recycle and pioneer: risky/early from emerging s0 (s0 0.56, s1 0.18, s2 0.26) and from apex s1
#   (s1 0.44, s0 0.30, s2 0.26); sustains renewal s2 0.58 and seeds next cycle s0 0.28 (s1 0.14).
B={
  ( (0.24, 0.12, 0.10),
    (0.64, 0.78, 0.56),
    (0.12, 0.10, 0.34) ),
  ( (0.20, 0.08, 0.10),
    (0.50, 0.28, 0.50),
    (0.30, 0.64, 0.40) ),
  ( (0.56, 0.30, 0.28),
    (0.18, 0.44, 0.14),
    (0.26, 0.26, 0.58) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-1.20, -2.00, 2.80}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.14, 0.70, 0.16}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.46, 0.28, 0.26}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-1.20, -2.00, 2.80), D=(0.14, 0.70, 0.16), E=(0.46, 0.28, 0.26):
#   EU(u) = sum_o q(o | u) C[o] = -1.2 q(o0|u) - 2.0 q(o1|u) + 2.8 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: riding the current format turns emerging novelty into saturation and re-saturates renewed work; explaining and democratizing converts apex saturation into accessible renewal but accelerates saturation when used on emerging or already renewed formats; recycling and pioneering sustains renewal and seeds the next emerging cycle but is too early while a format is emerging or at apex.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M44.json
# and the manuscript table; they are not hand-copied into this model file.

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
gamma: 16.0

## Footer

Media-Cycle Position Tracker v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M44 (Elena Burger: "New media gets old (and that’s a good thing)").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
