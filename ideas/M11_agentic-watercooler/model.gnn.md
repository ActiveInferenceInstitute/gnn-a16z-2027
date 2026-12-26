## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Engineered Serendipity Broker

## ModelAnnotation

A factored categorical Active Inference model of Maggie Hsu's engineered serendipity thesis, in which an agentic serendipity broker routes an agent request toward adjacent information and shared watercooler spaces. State factor s_retrieval has levels narrow_loop, loose_exposure, and fruitful_thread while s_shared_space distinguishes private_stack from shared_space, because loose sharing and shared-membership exposure jointly shape whether unexpected context can connect. Modalities o_match (exact_echo, adjacent_signal, fruitful_match) and o_context (same_context, cross_context) report noisy match and novelty readouts across all state combinations; adjacent signals dominate loose exposure (0.62 shared) and still compete with fruitful matches even when fruitfulness is real. Actions are u[0] Precision retrieval, u[1] Fuzzy adjacent search, and u[2] Watercooler release. Log-preferences C_match = (-1.8, 0.3, 2.1) and C_context = (-0.25, 0.15) reward fruitful matches and mildly prefer cross-context discovery, with D_retrieval = (0.66, 0.24, 0.10), D_shared_space = (0.68, 0.32), and habit E = (0.56, 0.28, 0.16) starting mostly narrow/private with a precision-retrieval habit; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_retrieval[3,1,type=float]
s_shared_space[2,1,type=float]
o_match[3,1,type=int]
o_context[2,1,type=int]
u[3,1,type=int]
A_match[3,3,2,type=float]
A_context[2,3,2,type=float]
B_retrieval[3,3,3,type=float]
B_shared_space[3,2,2,type=float]
C_match[3,type=float]
C_context[2,type=float]
D_retrieval[3,type=float]
D_shared_space[2,type=float]
E[3,type=float]

## Connections

D_retrieval>s_retrieval
(s_retrieval,u)>B_retrieval
B_retrieval>s_retrieval
D_shared_space>s_shared_space
(s_shared_space,u)>B_shared_space
B_shared_space>s_shared_space
(s_retrieval,s_shared_space)>A_match
A_match>o_match
C_match>o_match
(s_retrieval,s_shared_space)>A_context
A_context>o_context
C_context>o_context

## InitialParameterization

# A_match[outcome, s_retrieval, s_shared_space]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Exact echo dominates narrow/private (0.78) and stays high narrow/shared (0.62); adjacent signals dominate loose exposure (0.54 private, 0.62 shared); fruitful_match rises only with shared space and fruitful_thread (0.58) but remains noisy (0.34 private, 0.46 adjacent in fruitful/shared).
A_match={
 ((0.780, 0.620), (0.340, 0.160), (0.200, 0.060)),
 ((0.180, 0.300), (0.540, 0.620), (0.460, 0.360)),
 ((0.040, 0.080), (0.120, 0.220), (0.340, 0.580))
}

# A_context[outcome, s_retrieval, s_shared_space]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Cross-context increases with loose exposure and shared membership (0.70/0.80 for loose/fruitful shared) but appears as noise even in narrow/private (0.18), while fruitful/private still looks same-context 0.42 and cross-context 0.58, making novelty a weak standalone indicator.
A_context={
 ((0.820, 0.600), (0.540, 0.300), (0.420, 0.200)),
 ((0.180, 0.400), (0.460, 0.700), (0.580, 0.800))
}

# B_retrieval[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: narrow_loop, loose_exposure, fruitful_thread.
# Domain reading: Precision retrieval consolidates fruitful threads (fruitful->fruitful 0.60) but keeps narrow work narrow (0.80) and collapses loose exposure (loose->narrow 0.46); fuzzy search opens loose exposure from narrow (0.60) but dilutes fruitful threads (fruitful->loose 0.56); watercooler release mostly returns narrow echoes from narrow (narrow->narrow 0.76), converts loose exposure strongly to fruitful (0.66), and shakes fruitful threads back toward loose exposure (0.62).
B_retrieval={
 ((0.800, 0.460, 0.100),(0.140, 0.340, 0.300),(0.060, 0.200, 0.600)),
 ((0.260, 0.100, 0.120),(0.600, 0.500, 0.560),(0.140, 0.400, 0.320)),
 ((0.760, 0.080, 0.220),(0.180, 0.260, 0.620),(0.060, 0.660, 0.160))
}

# B_shared_space[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: private_stack, shared_space.
# Domain reading: Precision retrieval withdraws from shared context (shared->private 0.40, private->shared 0.16); fuzzy search opens shared membership (private->shared 0.52, shared->shared 0.70); watercooler release best establishes shared membership (private->shared 0.72, shared->shared 0.92).
B_shared_space={
 ((0.840, 0.400),(0.160, 0.600)),
 ((0.480, 0.300),(0.520, 0.700)),
 ((0.280, 0.080),(0.720, 0.920))
}

# C_match[outcome] log-preferences over exact_echo, adjacent_signal, fruitful_match.
C_match={(-1.800, 0.300, 2.100)}

# C_context[outcome] log-preferences over same_context, cross_context.
C_context={(-0.250, 0.150)}

# D_retrieval[state] prior over narrow_loop, loose_exposure, fruitful_thread.
D_retrieval={(0.660, 0.240, 0.100)}

# D_shared_space[state] prior over private_stack, shared_space.
D_shared_space={(0.680, 0.320)}

# E[action] habit prior over Precision retrieval, Fuzzy adjacent search, Watercooler release.
E={(0.560, 0.280, 0.160)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_retrieval, s_shared_space) and joint observation o = (o_match, o_context).
# Generative factorization: P(o | s) = A_match[o_match | s_retrieval,s_shared_space] * A_context[o_context | s_retrieval,s_shared_space].
# Action-conditioned transitions: P(s' | s, u) = B_retrieval[s_retrieval' | s_retrieval, u] * B_shared_space[s_shared_space' | s_shared_space, u].
# Observation log-preference (additive across modalities): C(o) = C_match[o_match] + C_context[o_context], with C_match = {(-1.800, 0.300, 2.100)}; C_context = {(-0.250, 0.150)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.560, 0.280, 0.160)} and gamma = 16.
# Mechanism: u[1] fuzzy search opens loose exposure from narrow/private work; u[2] watercooler release converts loose exposure plus shared membership into fruitful_thread but is noisy from a narrow private stack; u[0] precision retrieval verifies and consolidates fruitful threads while withdrawing from loose shared context.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M11.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_retrieval=HiddenStateFactor0
s_shared_space=HiddenStateFactor1
o_match=ObservationModality0
o_context=ObservationModality1
u=Action
A_match=LikelihoodMatrixModality0
A_context=LikelihoodMatrixModality1
B_retrieval=TransitionMatrixFactor0
B_shared_space=TransitionMatrixFactor1
C_match=PreferenceModality0
C_context=PreferenceModality1
D_retrieval=PriorFactor0
D_shared_space=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_retrieval: action_next_state_previous_state
b_tensor_order_shared_space: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Engineered Serendipity Broker v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M11; illustrative model, not an empirical forecast.

## Signature

pending
