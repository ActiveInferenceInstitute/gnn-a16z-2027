## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Experience-Seeking Consumer Choice

## ModelAnnotation
An illustrative factored categorical POMDP of the experiencemaxxing thesis in “Experiencemaxxing”, where a consumer allocates sessions among efficient utility work (u0), a solo AI experience (u1), and inviting friends to co-create (u2). State factors separate experience depth s_depth (Shallow/utilitarian, Responsive solo, Shared immersive) from memory persistence s_persistence (Stateless novelty vs Persistent memory/world), giving six joint states. Observation modalities separate experience outcome o_experience (flat/utilitarian, engaging adaptive, shared story worth remembering) from continuity o_continuity (one-off/forgettable vs memorable/return-worthy), giving six joint observations. C_experience=(-1.5, 0.8, 2.1), C_continuity=(-0.9, 1.1), D_depth=(0.66, 0.23, 0.11), D_persistence=(0.72, 0.28), and E=(0.52, 0.32, 0.16) encode hedonic stakes, starting point, and habit. Solo engagement builds responsive experiences and persistence, inviting friends converts responsive solo into shared co-creation but lapses without solo engagement, and utility keeps or drags sessions shallow; this is an illustrative factored categorical POMDP, not an empirical forecast of entertainment demand.

## StateSpaceBlock
s_depth[3,1,type=float]
s_persistence[2,1,type=float]
o_experience[3,1,type=int]
o_continuity[2,1,type=int]
u[3,1,type=int]
A_experience[3,3,2,type=float]
A_continuity[2,3,2,type=float]
B_depth[3,3,3,type=float]
B_persistence[3,2,2,type=float]
C_experience[3,type=float]
C_continuity[2,type=float]
D_depth[3,type=float]
D_persistence[2,type=float]
E[3,type=float]

## Connections
D_depth>s_depth
D_persistence>s_persistence
(s_depth,u)>B_depth
(s_persistence,u)>B_persistence
(s_depth,s_persistence)>A_experience
A_experience>o_experience
C_experience>o_experience
(s_depth,s_persistence)>A_continuity
A_continuity>o_continuity
C_continuity>o_continuity
B_depth>s_depth
B_persistence>s_persistence

## InitialParameterization
# A_experience[experience_outcome, s_depth, s_persistence]: probabilities over [flat, adaptive, shared story] sum to 1 per pair. Shallow+stateless reads flat 0.70 with novelty-adaptive 0.24; shallow+persistent reads adaptive 0.32; responsive+persistent reads adaptive 0.64 and shared 0.20; shared+persistent reads shared story 0.78.
# A_continuity[continuity, s_depth, s_persistence]: sums to 1 over [forgettable, memorable]. Stateless states read forgettable 0.86/0.72/0.58 across depth; persistent states read memorable 0.56/0.84/0.94.

A_experience={
 ((0.70,0.56),(0.30,0.16),(0.16,0.04)),
 ((0.24,0.32),(0.60,0.64),(0.34,0.18)),
 ((0.06,0.12),(0.10,0.20),(0.50,0.78))
}

A_continuity={
 ((0.86,0.44),(0.72,0.16),(0.58,0.06)),
 ((0.14,0.56),(0.28,0.84),(0.42,0.94))
}

# B_depth[u, next_depth, previous_depth]: action slices u0 utility, u1 solo, u2 invite; previous columns sum to 1. u0 keeps shallow 0.86 and drags responsive→shallow 0.52; u1 lifts shallow→responsive 0.56, consolidates responsive 0.64, keeps shared as responsive 0.54; u2 gives responsive→shared 0.72, premature from shallow 0.50, and from shared lapses to responsive 0.54/shallow 0.18 with 0.28 stay.
# B_persistence[u, next_persistence, previous_persistence]: 2x2 per action, columns sum to 1. u0 keeps stateless 0.86 and erodes persistent→stateless 0.52; u1 builds persistent 0.44 and retains 0.82; u2 builds persistent 0.56 and retains 0.76.

B_depth={
 ((0.86,0.52,0.36),(0.10,0.38,0.46),(0.04,0.10,0.18)),
 ((0.32,0.12,0.10),(0.56,0.64,0.54),(0.12,0.24,0.36)),
 ((0.50,0.05,0.18),(0.42,0.23,0.54),(0.08,0.72,0.28))
}

B_persistence={
 ((0.86,0.52),(0.14,0.48)),
 ((0.56,0.18),(0.44,0.82)),
 ((0.44,0.24),(0.56,0.76))
}

# C_experience=(−1.5, 0.8, 2.1); C_continuity=(−0.9, 1.1). Joint preference sums modalities.

C_experience={(-1.50, 0.80, 2.10)}

C_continuity={(-0.90, 1.10)}

# D_depth=(0.66, 0.23, 0.11); D_persistence=(0.72, 0.28).

D_depth={(0.66, 0.23, 0.11)}

D_persistence={(0.72, 0.28)}

# E=(0.52, 0.32, 0.16) over utility, solo experience, invite friends.

E={(0.52, 0.32, 0.16)}

## Equations
# Factored categorical POMDP for Experience-Seeking Consumer Choice:
# Joint hidden state s = (s_depth, s_persistence) with cardinalities 3 x 2 = 6;
# joint observation o = (o_experience, o_continuity) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_experience[o_experience | s_depth, s_persistence] * A_continuity[o_continuity | s_depth, s_persistence]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_depth[s_depth' | s_depth, u] * B_persistence[s_persistence' | s_persistence, u]
# Preference sums across modalities:
#   C(o) = C_experience[o_experience] + C_continuity[o_continuity] = (-1.50,0.80,2.10)[experience] + (-0.90,1.10)[continuity].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Utility (u0) keeps shallow sessions shallow (0.86) and erodes persistence (persistent→stateless 0.52); solo engagement (u1) lifts shallow into responsive 0.56, builds persistence 0.44, and sustains shared sessions only as responsive fallback 0.54; inviting friends (u2) converts responsive solo into shared co-creation 0.72 and builds persistence 0.56, but is premature from shallow 0.50 and lapses under repetition (shared→responsive 0.54, shared→shallow 0.18). Two modalities separate experience outcome from continuity, and novelty sheen lets shallow states look adaptive 0.24/0.32 while reading forgettable 0.86/0.44.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M37.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_depth=HiddenStateFactor0
s_persistence=HiddenStateFactor1
o_experience=ObservationModality0
o_continuity=ObservationModality1
u=Action
A_experience=LikelihoodMatrixModality0
A_continuity=LikelihoodMatrixModality1
B_depth=TransitionMatrixFactor0
B_persistence=TransitionMatrixFactor1
C_experience=PreferenceModality0
C_continuity=PreferenceModality1
D_depth=PriorFactor0
D_persistence=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_depth: action_next_state_previous_state
b_tensor_order_persistence: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Experience-Seeking Consumer Choice v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M37 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
