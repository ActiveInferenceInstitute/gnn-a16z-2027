## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Accountable-Cofounder Escalation

## ModelAnnotation
An illustrative factored categorical POMDP of the skin-in-the-game argument in “Your agents don’t have skin in the game”, where a solo founder chooses among asking an AI agent (u0), consulting an accountable counterpart (u1), and binding shared stakes (u2). Two state factors track accountability regime s_accountability (Unchecked assumption, Accountable challenge, Shared commitment) and candor/room to disagree s_candor (Guarded/avoidant, Candid/room to disagree), giving six joint states. Two observation modalities separate feedback signal type o_feedback (stake-free agreement/avoidance, trusted objection, shared decision with stakes) from stake visibility o_stake (invisible/agent-only vs real stake visible), giving six joint outcomes. C_feedback=(-2.4, 0.4, 2.0), C_stake=(-1.0, 0.8), D_accountability=(0.62, 0.25, 0.13), D_candor=(0.72, 0.28), and E=(0.58, 0.28, 0.14) encode stakes, starting point, and habit. Agent challenges can imitate objections while hiding stake, consulting builds candor, and binding converts challenge to shared commitment but erodes under repetition; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock
s_accountability[3,1,type=float]
s_candor[2,1,type=float]
o_feedback[3,1,type=int]
o_stake[2,1,type=int]
u[3,1,type=int]
A_feedback[3,3,2,type=float]
A_stake[2,3,2,type=float]
B_accountability[3,3,3,type=float]
B_candor[3,2,2,type=float]
C_feedback[3,type=float]
C_stake[2,type=float]
D_accountability[3,type=float]
D_candor[2,type=float]
E[3,type=float]

## Connections
D_accountability>s_accountability
D_candor>s_candor
(s_accountability,u)>B_accountability
(s_candor,u)>B_candor
(s_accountability,s_candor)>A_feedback
A_feedback>o_feedback
C_feedback>o_feedback
(s_accountability,s_candor)>A_stake
A_stake>o_stake
C_stake>o_stake
B_accountability>s_accountability
B_candor>s_candor

## InitialParameterization
# A_feedback[feedback_outcome, s_accountability, s_candor]: rows sum to 1 over the three outcomes for each (accountability, candor) pair. Unchecked states emit objection-like feedback 0.30 (guarded) and 0.36 (candid) while mostly producing stake-free agreement/avoidance (0.66/0.56); shared decisions dominate only at Shared commitment (0.44 guarded, 0.76 candid).
# A_stake[stake_visibility, s_accountability, s_candor]: outcome distributions sum to 1 over [invisible, visible]. Real stake is rarely visible at Unchecked (0.10 guarded, 0.42 candid), becomes visible at Accountable challenge+candid (0.88), and is strongest at Shared commitment+candid (0.96).

A_feedback={
 ((0.66,0.56),(0.30,0.16),(0.12,0.04)),
 ((0.30,0.36),(0.60,0.68),(0.44,0.20)),
 ((0.04,0.08),(0.10,0.16),(0.44,0.76))
}

A_stake={
 ((0.90,0.58),(0.66,0.12),(0.42,0.04)),
 ((0.10,0.42),(0.34,0.88),(0.58,0.96))
}

# B_accountability[u, next_accountability, previous_accountability]: action slices u0 ask-agent, u1 consult, u2 bind; columns (previous) sum to 1. u0 keeps Unchecked at 0.82 and erodes challenge to Unchecked at 0.55; u1 moves Unchecked to challenge 0.58 and renews challenge 0.62; u2 converts challenge to commitment 0.72 but from commitment erodes to challenge 0.52 with only 0.34 staying committed.
# B_candor[u, next_candor, previous_candor]: 2x2 per action, columns sum to 1. u0 keeps/erodes guard (0.85 from guarded, 0.55 from candid); u1 builds candor (0.48 guarded to candid, 0.82 candid retention); u2 creates candor from guarded at 0.40 but repeated binding can push candid back to guarded at 0.22.

B_accountability={
 ((0.82,0.55,0.08),(0.15,0.37,0.30),(0.03,0.08,0.62)),
 ((0.34,0.12,0.06),(0.58,0.62,0.36),(0.08,0.26,0.58)),
 ((0.58,0.04,0.14),(0.28,0.24,0.52),(0.14,0.72,0.34))
}

B_candor={
 ((0.85,0.55),(0.15,0.45)),
 ((0.52,0.18),(0.48,0.82)),
 ((0.60,0.22),(0.40,0.78))
}

# C_feedback=(−2.4, 0.4, 2.0); C_stake=(−1.0, 0.8). Joint preference is summed across modalities.

C_feedback={(-2.40, 0.40, 2.00)}

C_stake={(-1.00, 0.80)}

# D_accountability=(0.62, 0.25, 0.13); D_candor=(0.72, 0.28).

D_accountability={(0.62, 0.25, 0.13)}

D_candor={(0.72, 0.28)}

# E=(0.58, 0.28, 0.14) over u0 ask-agent, u1 consult, u2 bind.

E={(0.58, 0.28, 0.14)}

## Equations
# Factored categorical POMDP for Accountable-Cofounder Escalation:
# Joint hidden state s = (s_accountability, s_candor) with cardinalities 3 x 2 = 6;
# joint observation o = (o_feedback, o_stake) with cardinalities 3 x 2 = 6.
# Likelihood factorizes across modalities:
#   P(o | s) = A_feedback[o_feedback | s_accountability, s_candor] * A_stake[o_stake | s_accountability, s_candor]
# Transition factorizes across state factors:
#   P(s' | s, u) = B_accountability[s_accountability' | s_accountability, u] * B_candor[s_candor' | s_candor, u]
# Preference sums across modalities:
#   C(o) = C_feedback[o_feedback] + C_stake[o_stake] = (-2.40,0.40,2.00)[feedback] + (-1.00,0.80)[stake].
# Belief update after observation o_t and previous action u_{t-1}:
#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).
# Expected utility, state information gain, and one-step policy posterior:
#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);
#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).
#
# Here u0 ask-agent preserves shared commitment (0.62) inside accountability but rationalizes unchecked states (0.82) and erodes candor (0.55); u1 consult surfaces objection (0.58 from unchecked) and builds candor (0.48); u2 bind converts challenge to commitment (0.72) while over-binding erodes commitment (0.52 to challenge) and candor (0.22 to guarded). Because s_candor is separate from s_accountability, formal commitment without room to disagree remains distinguishable from candid shared consequences, and o_stake separates agent-only noise from real skin in the game.
#
# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized
# matrices in evidence/worked_examples/M32.json and the manuscript table; they are
# not hand-copied here.

## Time
Time=t
Dynamic
Discrete
ModelTimeHorizon=10

## ActInfOntologyAnnotation
s_accountability=HiddenStateFactor0
s_candor=HiddenStateFactor1
o_feedback=ObservationModality0
o_stake=ObservationModality1
u=Action
A_feedback=LikelihoodMatrixModality0
A_stake=LikelihoodMatrixModality1
B_accountability=TransitionMatrixFactor0
B_candor=TransitionMatrixFactor1
C_feedback=PreferenceModality0
C_stake=PreferenceModality1
D_accountability=PriorFactor0
D_candor=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_accountability: action_next_state_previous_state
b_tensor_order_candor: action_next_state_previous_state
num_timesteps: 10
gamma: 16.0

## Footer
Accountable-Cofounder Escalation v6 - factored categorical POMDP representation of a16z Big Ideas 2027 idea M32 (source contributors as in section.yaml). Illustrative factored model; not an empirical forecast.

## Signature
pending
