## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Hiring-Manager Honeypot

## ModelAnnotation
An illustrative factored categorical POMDP of the public-hiring-manager thesis in “2027 will be the year of ‘DMing the hiring manager’”, where a hiring manager chooses conventional JD publishing (u0), becoming a public honeypot (u1), or running upside-down DM hiring (u2). State factors separate attention-funnel stage s_funnel (Unseen behind JD, Honeypot attention, Upside-down conversations) from role design orientation s_role_fit (Fixed opening/process-first vs Shaped around candidate/people-first), giving six joint states. Observation modalities separate candidate signal o_candidate (AI slop/silence, top-talent attention, direct top-candidate DM) from role format o_role (fixed job spec vs shaped-around-candidate role), giving six joint observations. C_candidate=(-2.0, 0.8, 2.5), C_role=(-0.8, 1.0), D_funnel=(0.75, 0.18, 0.07), D_role_fit=(0.76, 0.24), and E=(0.60, 0.27, 0.13) encode stakes, start, and habit. Honeypot posts draw slop alongside attention, attention converts to DMs only when reach is replenished, and upside-down hiring shapes roles around people; this is an illustrative factored categorical POMDP, not an empirical forecast of hiring outcomes.

## StateSpaceBlock
s_funnel[3,1,type=float]
s_role_fit[2,1,type=float]
o_candidate[3,1,type=int]
o_role[2,1,type=int]
u[3,1,type=int]
A_candidate[3,3,2,type=float]
A_role[2,3,2,type=float]
B_funnel[3,3,3,type=float]
B_role_fit[3,2,2,type=float]
C_candidate[3,type=float]
C_role[2,type=float]
D_funnel[3,type=float]
D_role_fit[2,type=float]
E[3,type=float]

## Connections
D_funnel>s_funnel
D_role_fit>s_role_fit
(s_funnel,u)>B_funnel
(s_role_fit,u)>B_role_fit
(s_funnel,s_role_fit)>A_candidate
A_candidate>o_candidate
C_candidate>o_candidate
(s_funnel,s_role_fit)>A_role
A_role>o_role
C_role>o_role
B_funnel>s_funnel
B_role_fit>s_role_fit

## InitialParameterization
# A_candidate[candidate_signal, s_funnel, s_role_fit]: probabilities over [slop/silence, attention, direct DM] sum to 1 for each pair. Unseen+fixed emits slop 0.84; honeypot+fixed emits attention 0.62 and slop 0.30; honeypot+shaped emits direct DM 0.22; conversations+shaped emits direct DM 0.76.
# A_role[role_format, s_funnel, s_role_fit]: sums to 1 over [fixed spec, shaped role]. Fixed orientation reads fixed 0.86/0.74/0.62 across funnel stages; shaped orientation reads shaped 0.66/0.86/0.94 across funnel stages.

A_candidate={
 ((0.84,0.78),(0.30,0.24),(0.12,0.06)),
 ((0.12,0.16),(0.62,0.54),(0.30,0.18)),
 ((0.04,0.06),(0.08,0.22),(0.58,0.76))
}

A_role={
 ((0.86,0.34),(0.74,0.14),(0.62,0.06)),
 ((0.14,0.66),(0.26,0.86),(0.38,0.94))
}

# B_funnel[u, next_funnel, previous_funnel]: action slices u0 JD, u1 honeypot, u2 upside-down DM; previous columns sum to 1. u0 keeps unseen 0.84 and submerges attention 0.46; u1 turns unseen→attention 0.62, sustains attention 0.60, and replenishes attention from conversations 0.48; u2 gives attention→conversations 0.76, stalls cold from unseen 0.64, and from conversations erodes to attention 0.58.
# B_role_fit[u, next_role, previous_role]: 2x2 per action, columns sum to 1. u0 keeps fixed 0.88 and shaped→fixed 0.48; u1 raises fixed→shaped 0.26 with shaped retention 0.78; u2 raises fixed→shaped 0.62 and shaped retention 0.88.

B_funnel={
 ((0.84,0.46,0.30),(0.12,0.38,0.50),(0.04,0.16,0.20)),
 ((0.22,0.10,0.08),(0.62,0.60,0.48),(0.16,0.30,0.44)),
 ((0.64,0.04,0.14),(0.27,0.20,0.58),(0.09,0.76,0.28))
}

B_role_fit={
 ((0.88,0.48),(0.12,0.52)),
 ((0.74,0.22),(0.26,0.78)),
 ((0.38,0.12),(0.62,0.88))
}

# C_candidate=(−2.0, 0.8, 2.5); C_role=(−0.8, 1.0). Joint preference sums modalities.

C_candidate={(-2.00, 0.80, 2.50)}

C_role={(-0.80, 1.00)}

# D_funnel=(0.75, 0.18, 0.07); D_role_fit=(0.76, 0.24).

D_funnel={(0.75, 0.18, 0.07)}

D_role_fit={(0.76, 0.24)}

# E=(0.60, 0.27, 0.13) over JD, honeypot, upside-down DM.

E={(0.60, 0.27, 0.13)}

## Equations
# Factored categorical POMDP for Hiring-Manager Honeypot:
# Joint hidden state s = (s_funnel, s_role_fit) with cardinalities 3 x 2 = 6;
# joint observation o = (o_candidate, o_role) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_candidate[o_candidate | s_funnel, s_role_fit] * A_role[o_role | s_funnel, s_role_fit]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_funnel[s_funnel' | s_funnel, u] * B_role_fit[s_role_fit' | s_role_fit, u]
# Preference sums across modalities:
#   C(o) = C_candidate[o_candidate] + C_role[o_role] = (-2.00,0.80,2.50)[candidate] + (-0.80,1.00)[role].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Conventional JD publishing (u0) keeps unseen 0.84 and submerges attention 0.46 while keeping roles fixed (0.88); public honeypot reach (u1) turns unseen into attention 0.62, sustains attention 0.60, replenishes from conversations 0.48, and slowly shifts role format toward shaped (0.26 fixed→shaped, 0.78 shaped retention); upside-down DM hiring (u2) converts attention into direct conversations 0.76 and shapes roles strongly (0.62 fixed→shaped, 0.88 shaped retention), fails cold from unseen 0.64, and erodes conversations back to attention 0.58 when repeated without fresh reach. Two modalities keep candidate attention separate from role format, and honeypot reach emits slop 0.24–0.30 alongside attention.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M35.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=16

## ActInfOntologyAnnotation
s_funnel=HiddenStateFactor0
s_role_fit=HiddenStateFactor1
o_candidate=ObservationModality0
o_role=ObservationModality1
u=Action
A_candidate=LikelihoodMatrixModality0
A_role=LikelihoodMatrixModality1
B_funnel=TransitionMatrixFactor0
B_role_fit=TransitionMatrixFactor1
C_candidate=PreferenceModality0
C_role=PreferenceModality1
D_funnel=PriorFactor0
D_role_fit=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_funnel: action_next_state_previous_state
b_tensor_order_role_fit: action_next_state_previous_state
num_timesteps: 16
gamma: 16.0

## Footer
Hiring-Manager Honeypot v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M35 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
