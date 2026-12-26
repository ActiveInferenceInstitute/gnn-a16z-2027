## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Traction-First Seed Screen

## ModelAnnotation
An illustrative factored categorical POMDP of the traction-first screening thesis in “Revenue is the new pre-seed”, where a seed investor’s screening agent chooses proxy screening (u0), traction verification (u1), or commitment to a meeting or early check (u2). State factors separate screening basis s_screen (Unverified proxy match, Verified traction, Traction-backed commitment) from diligence depth s_diligence (Thin diligence, Deep system-level diligence), giving six joint states. Observation modalities separate screening signal o_signal (proxy-only, verified traction numbers, traction-backed meeting/check) from founder identity visibility o_identity (anonymous vs founder name revealed), giving six joint observations. C_signal=(-2.0, 0.5, 2.4), C_identity=(-0.7, 0.9), D_screen=(0.76, 0.16, 0.08), D_diligence=(0.78, 0.22), and E=(0.64, 0.24, 0.12) encode stakes, start, and habit. Proxy matches can fake traction and hide founder names, verification dips into systems to deepen diligence, and repeated commitments erode without fresh verification; this is an illustrative factored categorical POMDP, not an empirical forecast or investment model.

## StateSpaceBlock
s_screen[3,1,type=float]
s_diligence[2,1,type=float]
o_signal[3,1,type=int]
o_identity[2,1,type=int]
u[3,1,type=int]
A_signal[3,3,2,type=float]
A_identity[2,3,2,type=float]
B_screen[3,3,3,type=float]
B_diligence[3,2,2,type=float]
C_signal[3,type=float]
C_identity[2,type=float]
D_screen[3,type=float]
D_diligence[2,type=float]
E[3,type=float]

## Connections
D_screen>s_screen
D_diligence>s_diligence
(s_screen,u)>B_screen
(s_diligence,u)>B_diligence
(s_screen,s_diligence)>A_signal
A_signal>o_signal
C_signal>o_signal
(s_screen,s_diligence)>A_identity
A_identity>o_identity
C_identity>o_identity
B_screen>s_screen
B_diligence>s_diligence

## InitialParameterization
# A_signal[screening_signal, s_screen, s_diligence]: probabilities over [proxy-only, verified traction, meeting/check] sum to 1 per pair. Proxy+thin reads proxy 0.60 and pseudo-traction 0.34; proxy+deep reads proxy 0.50 and traction 0.42; verified+deep reads traction 0.84; commitment+deep reads meeting/check 0.76.
# A_identity[founder_identity, s_screen, s_diligence]: sums to 1 over [anonymous, name revealed]. Proxy states stay anonymous 0.95/0.88, verified traction 0.86/0.72, and commitment reveals founder name 0.70 (thin) or 0.92 (deep).

A_signal={
 ((0.60,0.50),(0.20,0.06),(0.16,0.05)),
 ((0.34,0.42),(0.66,0.84),(0.34,0.19)),
 ((0.06,0.08),(0.14,0.10),(0.50,0.76))
}

A_identity={
 ((0.95,0.88),(0.86,0.72),(0.30,0.08)),
 ((0.05,0.12),(0.14,0.28),(0.70,0.92))
}

# B_screen[u, next_screen, previous_screen]: action slices u0 proxy, u1 verify, u2 commit; previous columns sum to 1. u0 keeps proxy 0.86 and regresses traction 0.54; u1 gives proxy→traction 0.64, traction retention 0.58, commitment 0.48; u2 gives traction→commitment 0.73, stalls from proxy 0.68, and from commitment splits 0.46 traction / 0.46 commitment.
# B_diligence[u, next_diligence, previous_diligence]: 2x2 per action, columns sum to 1. u0 thin→thin 0.82; u1 thin→deep 0.66 and deep retention 0.86; u2 deep→thin 0.42 and thin→thin 0.70.

B_screen={
 ((0.86,0.54,0.34),(0.11,0.36,0.46),(0.03,0.10,0.20)),
 ((0.20,0.06,0.08),(0.64,0.58,0.44),(0.16,0.36,0.48)),
 ((0.68,0.05,0.08),(0.22,0.22,0.46),(0.10,0.73,0.46))
}

B_diligence={
 ((0.82,0.46),(0.18,0.54)),
 ((0.34,0.14),(0.66,0.86)),
 ((0.70,0.42),(0.30,0.58))
}

# C_signal=(−2.0, 0.5, 2.4); C_identity=(−0.7, 0.9). Joint preference sums modalities.

C_signal={(-2.00, 0.50, 2.40)}

C_identity={(-0.70, 0.90)}

# D_screen=(0.76, 0.16, 0.08); D_diligence=(0.78, 0.22).

D_screen={(0.76, 0.16, 0.08)}

D_diligence={(0.78, 0.22)}

# E=(0.64, 0.24, 0.12) over proxy, verify, commit.

E={(0.64, 0.24, 0.12)}

## Equations
# Factored categorical POMDP for Traction-First Seed Screen:
# Joint hidden state s = (s_screen, s_diligence) with cardinalities 3 x 2 = 6;
# joint observation o = (o_signal, o_identity) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_signal[o_signal | s_screen, s_diligence] * A_identity[o_identity | s_screen, s_diligence]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_screen[s_screen' | s_screen, u] * B_diligence[s_diligence' | s_diligence, u]
# Preference sums across modalities:
#   C(o) = C_signal[o_signal] + C_identity[o_identity] = (-2.00,0.50,2.40)[signal] + (-0.70,0.90)[identity].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Proxy screening (u0) is legacy opacity: it keeps proxy matches unverified (0.86) and regresses traction and commitment while keeping diligence thin (0.82). Verifying traction (u1) converts proxy matches (0.64 to traction) and connects systems (0.66 thin→deep), making verified traction read sharply (A_signal 0.84 at traction+deep) while commitment still retains some commitment (0.48). Committing (u2) converts verified traction to commitment (0.73) and reveals founder identity (A_identity 0.70/0.92) but stalls from proxies (0.68), erodes under repetition, and decays diligence. Proxy matches emit pseudo-traction noise 0.34/0.42 and stay anonymous, so screening basis and diligence depth must be inferred jointly.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M34.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=14

## ActInfOntologyAnnotation
s_screen=HiddenStateFactor0
s_diligence=HiddenStateFactor1
o_signal=ObservationModality0
o_identity=ObservationModality1
u=Action
A_signal=LikelihoodMatrixModality0
A_identity=LikelihoodMatrixModality1
B_screen=TransitionMatrixFactor0
B_diligence=TransitionMatrixFactor1
C_signal=PreferenceModality0
C_identity=PreferenceModality1
D_screen=PriorFactor0
D_diligence=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_screen: action_next_state_previous_state
b_tensor_order_diligence: action_next_state_previous_state
num_timesteps: 14
gamma: 16.0

## Footer
Traction-First Seed Screen v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M34 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
