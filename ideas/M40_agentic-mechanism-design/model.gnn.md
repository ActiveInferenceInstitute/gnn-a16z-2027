# GNN Model: Agentic Marketplace Mechanism

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Agentic Marketplace Mechanism

## ModelAnnotation

A two-sided marketplace platform designer chooses whether to treat agents like human users (u[0]), block or restrict agents into a gated lane (u[1]), or design an agent-native mechanism with richer interfaces and shared offer visibility (u[2]) while market quality of the agent channel is hidden. Hidden states are a legacy or blocked channel s[0], a rich interface without shared offers s[1] where agents can disclose selectively but cannot see each other's offers, and an agent-native mechanism s[2] with shared offer boards; observations o[0] strained interaction, o[1] partial agent fit, and o[2] well-run market are noisy because legacy human flows can look partial, rich interfaces without offer visibility can produce strained hold-ups, and experimental churn in native mechanisms can regress. C=(-2.1, 0.55, 2.4) ranks a well-run agent market above partial fit above strain, D=(0.78, 0.16, 0.06) starts mostly legacy because platforms so far treated agents as humans or blocked them, and E=(0.38, 0.34, 0.28) carries incumbent human-style and blocking habits. B gives each posture a distinct causal profile: human-style treatment slowly reaches partial fit and consolidates it but erodes native mechanisms; restricted gating restores order from a chaotic legacy channel but breaks richer channels; native design mostly stalls from legacy, converts partial fit with experimental churn, and sustains the native market imperfectly. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of agentic marketplace design.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows observations, columns hidden states; o[0]=strained agent interaction, o[1]=partial agent fit, o[2]=well-run agent market; s[0]=legacy or blocked agent channel, s[1]=rich interface without shared offers, s[2]=agent-native mechanism
B[3,3,3,type=float]     # Transition tensor B[u,next,prev]; u[0]=treat agents as humans, u[1]=block or restrict agents, u[2]=design agent-native mechanism
C[3,type=float]         # Log-preference over observations o[0..2]: C=(-2.1, 0.55, 2.4)
D[3,1,type=float]       # Prior over initial hidden states s[0..2]: D=(0.78, 0.16, 0.06)
E[3,type=float]         # Habit prior over actions u[0..2]: E=(0.38, 0.34, 0.28)
s[3,1,type=float]       # Current belief q(s): s[0]=legacy or blocked agent channel (agents forced through human UI or blocked; thin interface); s[1]=rich interface without shared offers (selective disclosure possible, no global offer visibility); s[2]=agent-native mechanism (rich interface plus shared offer board for agent-to-agent negotiation)
s_prime[3,1,type=float] # Predicted next-state belief q(s')
o[3,1,type=int]         # Observation: o[0]=strained agent interaction (failed, blocked, or adversarial flows); o[1]=partial agent fit (agents act and disclose selectively but cannot easily compare offers); o[2]=well-run agent market (buyer and seller agents negotiate terms smoothly)
u[1,type=int]           # Chosen action: u[0]=treat agents as humans (safe human-style baseline; opens partial fit from legacy, erodes native mechanism); u[1]=block or restrict agents (gated lane restores order from chaotic legacy but severs richer channels); u[2]=design agent-native mechanism (adds shared offer visibility; experimental churn from partial and native states)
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

# A[o,s]=P(o|s); rows o0..o2, columns s0..s2; every column sums to 1. Asymmetric readouts:
#   legacy/blocked s0 often looks strained (0.56) but routine human-UI transactions can look like partial fit (0.36);
#   rich interface without shared offers s1 looks partial (0.50) yet hidden-offer hold-ups and races emit strained o0 (0.34);
#   agent-native s2 mostly runs well (0.64) but experimental churn still emits strained o0 (0.11) and partial o1 (0.25).
A={
  (0.56, 0.34, 0.11),
  (0.36, 0.50, 0.25),
  (0.08, 0.16, 0.64)
}

# B[u,next,prev] stored as (action, next_state, previous_state). Within each action slice rows are next
# states s0..s2 and columns are previous states; every column sums to 1.
# u0 treat agents as humans: slowly opens a partial human-style interface from legacy s0 -> s1 0.38 (s0 0.54),
#   consolidates partial fit s1 -> s1 0.62 (s2 0.22), and drags native s2 back to s1/s0 (0.50/0.18, s2 0.32).
# u1 block or restrict into a gated allowlisted lane: from chaotic legacy s0 it restores orderly partial fit
#   s1 0.60 (s0 0.32, s2 0.08), but from rich s1 it breaks interface continuity back to legacy s0 0.50,
#   and from native s2 it severs shared offer visibility back to s0 0.48/s1 0.36 (s2 0.16).
# u2 design agent-native: mostly stalls from legacy s0 0.68 because offer boards cannot run on a blocked channel;
#   from s1 adds shared offer visibility toward s2 0.44 with real experimental churn to s1 0.32/s0 0.24;
#   from s2 sustains the market 0.52 amid churn to s1 0.32/s0 0.16.
B={
  ( (0.54, 0.16, 0.18),
    (0.38, 0.62, 0.50),
    (0.08, 0.22, 0.32) ),
  ( (0.32, 0.50, 0.48),
    (0.60, 0.40, 0.36),
    (0.08, 0.10, 0.16) ),
  ( (0.68, 0.30, 0.16),
    (0.24, 0.44, 0.32),
    (0.08, 0.26, 0.52) )
}

# C: log-preferences over o[0..2] with ordering explained in ModelAnnotation.
C={-2.10, 0.55, 2.40}

# D: prior over initial hidden states s[0..2]; sums to 1.
D={0.78, 0.16, 0.06}

# E: habit prior over actions u[0..2]; sums to 1.
E={0.38, 0.34, 0.28}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),
# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =
# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.
# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).
# Bayesian belief update after observing o_t following previous action u_{t-1}:
#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,
# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.
# Pragmatic value with C=(-2.10, 0.55, 2.40), D=(0.78, 0.16, 0.06), E=(0.38, 0.34, 0.28):
#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0|u) + 0.55 q(o1|u) + 2.4 q(o2|u).
# Epistemic value, expected state information gain:
#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:
#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,
#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).
# Mechanism: Human-style treatment is the safe incremental path from a legacy channel to partial fit, restricted gating is a legacy-only containment move that backfires on richer channels, and agent-native mechanism design is the only posture that builds shared offer visibility into a well-run market but carries real experimental churn.
# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M40.json
# and the manuscript table; they are not hand-copied into this model file.

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=15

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
num_timesteps: 15
gamma: 16.0

## Footer

Agentic Marketplace Mechanism v4 - GNN representation of a16z Big Ideas 2027 idea M40 (Pranav Garimidi: "Mechanism design by agents becomes real").
v4 redesign: situation-specific asymmetric A, distinct state-contingent B mechanisms, exact C substitution, and evidence-generated worked values.
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
