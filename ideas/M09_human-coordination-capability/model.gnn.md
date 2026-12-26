# GNN Model: Coordination-Aware Change Agent

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Coordination-Aware Change Agent

## ModelAnnotation

A compact categorical Active Inference model of Anish Acharya's thesis that human coordination becomes a model capability, in which the decision maker is an enterprise change agent—a model pursuing a long-horizon reorganization—choosing how to enlist humans and diffuse change. Hidden state s[0] is coordination blocked, s[1] is human coordination in progress, and s[2] is coordination unlocked and diffusing; observations o[0] are stalled and misaligned, o[1] is responsive engagement, and o[2] is aligned adoption. Actions u[0] phone the human with authority who can change incentives, comp, or access, u[1] request access and set up meetings with stakeholders, and u[2] parallelize outreach as a tireless swarm across teams. Responsive meetings are deliberately a weak signal that appears in all three states (o[1] 0.24/0.52/0.22 across s0/s1/s2), and diffusing organizations still produce stalled readouts (o[0] 0.16 in s2) when credit disputes or attention fade reopen conflict, so the agent cannot treat polite engagement or apparent progress as proof that authority and incentives have shifted; it must infer whether comp-plan or credit conflicts still block change. The log-preference vector C = (-2.2, 0.15, 2.35) orders aligned adoption above responsive engagement above stalled misalignment, the prior D = (0.54, 0.30, 0.16) starts mostly blocked with residual uncertainty, and the habit prior E = (0.36, 0.42, 0.22) over-weights familiar access requests and meetings over swarm diffusion; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.

## StateSpaceBlock

A[3,3,type=float]       # Likelihood P(o | s): rows o[0..2], columns s[0..2]
B[3,3,3,type=float]     # Transition tensor: [action u[0..2], next state s'[0..2], previous state s[0..2]]
C[3,type=float]         # Log-preference over observations: o[0]=stalled and misaligned: refusals, conflicting metrics, or credit disputes, o[1]=responsive engagement: reply, scheduled meeting, or polite negotiation (weak evidence), o[2]=aligned adoption: decision enacted and change spreading
D[3,1,type=float]       # Prior over initial hidden states: s[0]=coordination blocked by misaligned incentives, credit disputes, or missing authority, s[1]=human coordination in progress: meetings, access requests, or persuasion under way, s[2]=coordination unlocked and diffusing across teams
E[3,type=float]         # Habit prior over actions: u[0]=phone or escalate to the human with authority to change comp, policy, or access, u[1]=request access, set up meetings, and persuade stakeholders, u[2]=parallelize outreach across teams as a tireless swarm
s[3,1,type=float]       # Current hidden-state belief over s[0]=coordination blocked by misaligned incentives, credit disputes, or missing authority, s[1]=human coordination in progress: meetings, access requests, or persuasion under way, s[2]=coordination unlocked and diffusing across teams
s_prime[3,1,type=float] # Next hidden-state belief over s'[0..2] with the same state meanings
o[3,1,type=int]         # Observation: o[0]=stalled and misaligned: refusals, conflicting metrics, or credit disputes, o[1]=responsive engagement: reply, scheduled meeting, or polite negotiation (weak evidence), o[2]=aligned adoption: decision enacted and change spreading
u[1,type=int]           # Chosen action index: u[0]=phone or escalate to the human with authority to change comp, policy, or access, u[1]=request access, set up meetings, and persuade stakeholders, u[2]=parallelize outreach across teams as a tireless swarm
π[3,type=float]         # Policy over the three actions u[0..2]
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

# A: P(o | s); rows o[0..2], columns s[0..2], every column sums to 1.
# o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption.
# Responsive engagement is nearly uninformative (0.24/0.52/0.22 across s0/s1/s2):
# polite replies and meetings happen while authority is still blocked and continue during
# diffusion. Negotiation friction produces stalled readouts in s1 (0.28) and adoption leaks
# early (0.20), while diffusing s2 still shows stalled readouts when credit disputes reopen
# (o[0] 0.16) and aligned adoption remains rare in s0 (0.04).
A={
  (0.72, 0.28, 0.16),
  (0.24, 0.52, 0.22),
  (0.04, 0.20, 0.62)
}

# B: stored as (action, next_state, previous_state). Within each action slice,
# rows are next states s'[0..2] and columns are previous states s[0..2]; every column sums to 1.
# s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked and diffusing.
# u[0] phone the human with authority: authority escalation unlocks blocked s0 (s1 0.50, s2 0.34),
#   accelerates s1 toward s2 (0.46), but interrupts diffusion from s2 and reopens credit/attention
#   disputes (s0 0.20, s1 0.38, s2 0.42).
# u[1] request access and set up meetings: coalition-building is slow from blocked s0 (s0 0.56),
#   is the strongest alignment route from s1 (s2 0.58), and meeting overhead re-litigates diffusion
#   from s2 (s0 0.24, s1 0.36, s2 0.40).
# u[2] parallelize outreach as a swarm: without authority alignment it hits organizational antibodies
#   from blocked s0 (s0 0.64, s1 0.22, s2 0.14), amplifies momentum from s1 (s2 0.46), and best
#   sustains diffusion from s2 (0.46) though attention fade and credit disputes drift it back.
B={
  ( (0.16, 0.12, 0.20),
    (0.50, 0.42, 0.38),
    (0.34, 0.46, 0.42) ),
  ( (0.56, 0.08, 0.24),
    (0.34, 0.34, 0.36),
    (0.10, 0.58, 0.40) ),
  ( (0.64, 0.16, 0.18),
    (0.22, 0.38, 0.36),
    (0.14, 0.46, 0.46) )
}

# C: log preferences over observations; o[0] < o[1] < o[2].
C={(-2.20, 0.15, 2.35)}

# D: prior over initial hidden states; sums to 1 and matches the situation's starting point.
D={(0.54, 0.30, 0.16)}

# E: habit prior over actions; sums to 1 and encodes real actor bias.
E={(0.36, 0.42, 0.22)}

## Equations

# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).
# A[o, s] = P(o | s) with o[0]=stalled and misaligned: refusals, conflicting metrics, or credit disputes, o[1]=responsive engagement: reply, scheduled meeting, or polite negotiation (weak evidence),
# o[2]=aligned adoption: decision enacted and change spreading; s[0]=coordination blocked by misaligned incentives, credit disputes, or missing authority,
# s[1]=human coordination in progress: meetings, access requests, or persuasion under way, s[2]=coordination unlocked and diffusing across teams.
# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=phone or escalate to the human with authority to change comp, policy, or access,
# u[1]=request access, set up meetings, and persuade stakeholders, u[2]=parallelize outreach across teams as a tireless swarm.
# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').
# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):
#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),
#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).
# Expected utility (pragmatic value):
#   EU(u) = sum_o q(o | u) C[o] = -2.20 q(o0 | u) + 0.15 q(o1 | u) + 2.35 q(o2 | u).
# Expected state information gain (epistemic value):
#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention):
#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.36, 0.42, 0.22)} and gamma = 16.
# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)
# Mechanism: phoning the right human u[0] is the escalation route out of blocked s[0];
# requesting access and meetings u[1] is the coalition route from s[1] to s[2]; parallel swarm
# outreach u[2] amplifies and sustains diffusion at s[2] but backfires against an unaligned s[0].
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M09.json and the manuscript table.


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

Coordination-Aware Change Agent v5.0.0 (scholarly enriched Active Inference model) - GNN representation of a16z Big Ideas 2027 idea M09 (Anish Acharya, Apps: "Human coordination becomes a model capability").
Illustrative 3x3x3 categorical POMDP; not an empirical forecast.

## Signature

pending
