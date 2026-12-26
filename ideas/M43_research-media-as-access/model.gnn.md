# GNN Model: Lab-to-Media Distribution Funnel

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Lab-to-Media Distribution Funnel

## ModelAnnotation

A research-media editor or platform lead at an a16z-style media arm chooses how to give a lab a distribution platform: pitch the lab directly (u[0]), extend the originals format (u[1]), or collaborate with MTS (u[2]) while the lab's access funnel stage is hidden. Hidden states are unmediated research s[0], access in progress s[1] (lab engaged and research being packaged), and distribution access realized s[2] where audience reach can yield early spinout discovery, talent-scouting relationships, and brand goodwill; observations o[0] weak demand, o[1] early engagement, and o[2] strong demand proof are noisy because packaging progress can look weak or merely engaging while a single spike can look like proof. In this v5 refinement A makes unmediated labs more clearly weak-demand (o0 0.80, o1 0.14, o2 0.06) and access-in-progress slightly more likely to show early engagement (o1 0.48, o0 0.44, o2 0.08), sharpening the distinction between an uncontacted lab and one being packaged. C=(-2.1, 0.5, 2.3) ranks strong demand proof over early engagement over weak demand, D=(0.60, 0.26, 0.14) concentrates on unmediated research because labs need a distribution platform, and E=(0.30, 0.42, 0.28) reflects a media organization's originals-format habit. B gives the formats different mechanisms: direct pitching is relationship-first and best from unmediated s[0] into progress s[1]; originals packaging converts active engagement s[1] into realized access s[2] but stalls without lab access and saturates from s[2]; MTS collaboration is distribution-partner-first and best sustains s[2] while slower from s[0]. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of research-media strategy.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=weak demand signal, o[1]=early engagement signal, o[2]=strong demand proof; s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-2.1, 0.5, 2.3)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.6, 0.26, 0.14)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.3, 0.42, 0.28)
s[3,1,type=float]       # Current belief q(s): s[0]=unmediated research (lab has research but no media distribution or audience access); s[1]=access in progress (lab engaged, research being packaged for science communication); s[2]=distribution access realized (lab research reaches broad audience; spinout/talent/brand access)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=weak demand signal (little audience engagement or awareness for the research); o[1]=early engagement signal (some audience traction or editorial progress); o[2]=strong demand proof (viewership like the essay's Paper Club example or clear access payoff)
u[1,type=int]           # Chosen action: u[0]=pitch labs directly (relationship-first access; strong from unmediated research; slow to sustain reach alone); u[1]=extend originals format (editorial packaging; converts engagement to proof, misaligned without lab access, saturates); u[2]=collaborate with MTS (distribution partner; best sustains realized reach, slower from unmediated research)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Asymmetric readouts (v5 refinement):
#   unmediated s0 mostly reads weak demand o0 0.80, but a promising lab can show early buzz o1 0.14 and rare viral o2 0.06;
#   in-progress s1 is noisy: slow packaging reads weak o0 0.44, early engagement o1 0.48, and only rare spikes read as proof o2 0.08;
#   realized access s2 emits strong proof o2 0.70, though follow-up pieces read as early engagement o1 0.25 or weak o0 0.05.
A={
  (0.80, 0.44, 0.05),
  (0.14, 0.48, 0.25),
  (0.06, 0.08, 0.70)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 pitch labs directly: from unmediated s0 reaches s1 0.56 (s0 0.34, s2 0.10); from s1 moves to
#   s0 0.16/s1 0.42/s2 0.42; from s2 sustains s2 0.56 (s1 0.30, s0 0.14).
# u1 extend originals format: misaligned without lab access from s0 (stays s0 0.62, s1 0.26, s2 0.12);
#   converts engagement s1 into proof s2 0.50 (s1 0.36, s0 0.14); saturates from s2 (s2 0.46, s1 0.38, s0 0.16).
# u2 collaborate with MTS: slow from s0 (s0 0.48, s1 0.40, s2 0.12); builds from s1 (s1 0.44, s2 0.40,
#   s0 0.16); best sustains realized distribution from s2 (s2 0.58, s1 0.32, s0 0.10).
B={
  ( (0.34, 0.16, 0.14),
    (0.56, 0.42, 0.30),
    (0.10, 0.42, 0.56) ),
  ( (0.62, 0.14, 0.16),
    (0.26, 0.36, 0.38),
    (0.12, 0.50, 0.46) ),
  ( (0.48, 0.16, 0.10),
    (0.40, 0.44, 0.32),
    (0.12, 0.40, 0.58) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-2.10, 0.50, 2.30}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.60, 0.26, 0.14}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.30, 0.42, 0.28}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-2.10, 0.50, 2.30), D=(0.60, 0.26, 0.14), E=(0.30, 0.42, 0.28):
#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0|u) + 0.5 q(o1|u) + 2.3 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: research labs need a distribution platform and relationship access, so direct pitching opens labs and originals packaging turns engagement into strong proof, while MTS collaboration supplies durable distribution once access is realized; using originals packaging without lab access or over-explaining an already-realized format backfires.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M43.json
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

Lab-to-Media Distribution Funnel v5.0.0 - GNN representation of a16z Big Ideas 2027 idea M43 (Steven Xiao: "Research media as access").
v5.0.0 scholarship-enrichment pass: refined asymmetries/mechanisms, exact C substitution, structured scholarship rationale, distinct seed-0 trace.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
