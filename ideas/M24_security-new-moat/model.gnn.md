# GNN Model: Trust-Moat Investment Game

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Trust-Moat Investment Game

## ModelAnnotation

This is a custom factored categorical POMDP of the security-as-moat thesis in "Security is the New Moat": a vendor leadership team acts using two state factors (s_security size 3: exposed_distrusted, investing_hardening, trust_moat_established; s_trust_environment size 4 crossing fragile or durable customer trust with low-obscurity-era or high-AI-attack pressure) and two observation modalities (o_market size 3 and o_trust_audit size 2). Action u chooses relying on obscurity, investing in security hardening, or competing on features; A_market and A_trust_audit encode security-marketing confusions and noisy trust audits, while B_security and B_trust_environment encode obscurity erosion, track-record trust building, feature distraction/leverage, and attack-pressure dynamics. C_market=(-1.8, 0.05, 1.5) and C_trust_audit=(-0.7, 0.9) rank trusted protection with verified retention highest, D starts exposed with fragile trust under high attack pressure, and E=(0.40, 0.26, 0.34) reflects obscurity and feature bias. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_security[3,1,type=float]
s_trust_environment[4,1,type=float]
o_market[3,1,type=int]
o_trust_audit[2,1,type=int]
u[3,1,type=int]
A_market[3, 3, 4,type=float]
A_trust_audit[2, 3, 4,type=float]
B_security[3,3,3,type=float]
B_trust_environment[3,4,4,type=float]
C_market[3,type=float]
C_trust_audit[2,type=float]
D_security[3,type=float]
D_trust_environment[4,type=float]
E[3,type=float]

## Connections

D_security>s_security
D_trust_environment>s_trust_environment
(s_security,u)>B_security
(s_trust_environment,u)>B_trust_environment
(s_security,s_trust_environment)>A_market
A_market>o_market
C_market>o_market
(s_security,s_trust_environment)>A_trust_audit
A_trust_audit>o_trust_audit
C_trust_audit>o_trust_audit
B_security>s_security
B_trust_environment>s_trust_environment

## InitialParameterization

# A_market and A_trust_audit encode noisy market/security and trust audits: exposed vendors can look like visible hardening or early trust through marketing, investing vendors still see incidents, and trusted protectors face rare breaches while trusted_protector dominates. B_security and B_trust_environment encode obscurity erosion, security track-record building, feature competition, trust durability, and AI attack pressure. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_market rows are o_market outcomes ['breach_or_churn', 'hardening_visible', 'trusted_protector']; columns are (s_security, s_trust_environment) in declaration order; each column sums to 1.
#   modal outcome by state combo: [exposed_distrusted: 0,0->breach_or_churn 0.58; 0,1->breach_or_churn 0.62; 0,2->breach_or_churn 0.48; 0,3->breach_or_churn 0.52] [investing_hardening: 1,0->hardening_visible 0.54; 1,1->hardening_visible 0.54; 1,2->hardening_visible 0.54; 1,3->hardening_visible 0.54] [trust_moat_established: 2,0->trusted_protector 0.64; 2,1->trusted_protector 0.6; 2,2->trusted_protector 0.74; 2,3->trusted_protector 0.7]
# A_trust_audit rows are o_trust_audit outcomes ['trust_unproven', 'trust_verified_retention']; columns are (s_security, s_trust_environment) in declaration order; each column sums to 1.
#   modal outcome by state combo: [exposed_distrusted: 0,0->trust_unproven 0.92; 0,1->trust_unproven 0.94; 0,2->trust_verified_retention 0.52; 0,3->trust_unproven 0.56] [investing_hardening: 1,0->trust_unproven 0.76; 1,1->trust_unproven 0.84; 1,2->trust_verified_retention 0.68; 1,3->trust_verified_retention 0.6] [trust_moat_established: 2,0->trust_unproven 0.6; 2,1->trust_unproven 0.68; 2,2->trust_verified_retention 0.84; 2,3->trust_verified_retention 0.76]
# B_security rows are next s_security levels ['exposed_distrusted', 'investing_hardening', 'trust_moat_established'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Rely on obscurity: exposed_distrusted->exposed_distrusted 0.78; investing_hardening->exposed_distrusted 0.56; trust_moat_established->investing_hardening 0.42
#   u1 Invest in security hardening: exposed_distrusted->investing_hardening 0.64; investing_hardening->trust_moat_established 0.7; trust_moat_established->trust_moat_established 0.58
#   u2 Compete on features: exposed_distrusted->exposed_distrusted 0.66; investing_hardening->investing_hardening 0.42; trust_moat_established->trust_moat_established 0.82
# B_trust_environment rows are next s_trust_environment levels ['fragile_trust_low_attack', 'fragile_trust_high_attack', 'durable_trust_low_attack', 'durable_trust_high_attack'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Rely on obscurity: fragile_trust_low_attack->fragile_trust_high_attack 0.464; fragile_trust_high_attack->fragile_trust_low_attack 0.56; durable_trust_low_attack->fragile_trust_high_attack 0.348; durable_trust_high_attack->fragile_trust_low_attack 0.42
#   u1 Invest in security hardening: fragile_trust_low_attack->durable_trust_low_attack 0.4092; fragile_trust_high_attack->durable_trust_low_attack 0.3224; durable_trust_low_attack->durable_trust_low_attack 0.4488; durable_trust_high_attack->durable_trust_low_attack 0.3536
#   u2 Compete on features: fragile_trust_low_attack->fragile_trust_low_attack 0.4608; fragile_trust_high_attack->fragile_trust_low_attack 0.4224; durable_trust_low_attack->durable_trust_low_attack 0.4752; durable_trust_high_attack->durable_trust_low_attack 0.4356
# C_market over ['breach_or_churn', 'hardening_visible', 'trusted_protector']: {(-1.8, 0.05, 1.5)}
# C_trust_audit over ['trust_unproven', 'trust_verified_retention']: {(-0.7, 0.9)}
# D_security over ['exposed_distrusted', 'investing_hardening', 'trust_moat_established']: {(0.62, 0.24, 0.14)}
# D_trust_environment over ['fragile_trust_low_attack', 'fragile_trust_high_attack', 'durable_trust_low_attack', 'durable_trust_high_attack']: {(0.198, 0.462, 0.102, 0.238)}
# E over actions Rely on obscurity, Invest in security hardening, Compete on features: {(0.4, 0.26, 0.34)}

A_market={
  ((0.5800, 0.6200, 0.4800, 0.5200), (0.2400, 0.2800, 0.1400, 0.1800), (0.1200, 0.1600, 0.0200, 0.0600)),
  ((0.3200, 0.3200, 0.3200, 0.3200), (0.5400, 0.5400, 0.5400, 0.5400), (0.2400, 0.2400, 0.2400, 0.2400)),
  ((0.1000, 0.0600, 0.2000, 0.1600), (0.2200, 0.1800, 0.3200, 0.2800), (0.6400, 0.6000, 0.7400, 0.7000))
}

A_trust_audit={
  ((0.9200, 0.9400, 0.4800, 0.5600), (0.7600, 0.8400, 0.3200, 0.4000), (0.6000, 0.6800, 0.1600, 0.2400)),
  ((0.0800, 0.0600, 0.5200, 0.4400), (0.2400, 0.1600, 0.6800, 0.6000), (0.4000, 0.3200, 0.8400, 0.7600))
}

B_security={
  ((0.7800, 0.5600, 0.4000), (0.1400, 0.3400, 0.4200), (0.0800, 0.1000, 0.1800)),
  ((0.2200, 0.0600, 0.0800), (0.6400, 0.2400, 0.3400), (0.1400, 0.7000, 0.5800)),
  ((0.6600, 0.2600, 0.0400), (0.2400, 0.4200, 0.1400), (0.1000, 0.3200, 0.8200))
}

B_trust_environment={
  ((0.3360, 0.5600, 0.2520, 0.4200), (0.4640, 0.2400, 0.3480, 0.1800), (0.0840, 0.1400, 0.1680, 0.2800), (0.1160, 0.0600, 0.2320, 0.1200)),
  ((0.2508, 0.1976, 0.2112, 0.1664), (0.1292, 0.1824, 0.1088, 0.1536), (0.4092, 0.3224, 0.4488, 0.3536), (0.2108, 0.2976, 0.2312, 0.3264)),
  ((0.4608, 0.4224, 0.2448, 0.2244), (0.1792, 0.2176, 0.0952, 0.1156), (0.2592, 0.2376, 0.4752, 0.4356), (0.1008, 0.1224, 0.1848, 0.2244))
}

C_market={(-1.8000, 0.0500, 1.5000)}
C_trust_audit={(-0.7000, 0.9000)}
D_security={(0.6200, 0.2400, 0.1400)}
D_trust_environment={(0.1980, 0.4620, 0.1020, 0.2380)}
E={(0.4000, 0.2600, 0.3400)}

## Equations

# Factored categorical POMDP for Trust-Moat Investment Game (idea M24):
# Joint hidden state s = (s_security, s_trust_environment) with 12 joint states; joint observation o = (o_market, o_trust_audit) with 6 joint observations.
# Observation likelihood: P(o | s) = A_market[o_market | s_security, s_trust_environment] * A_trust_audit[o_trust_audit | s_security, s_trust_environment] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_security[s_security' | s_security, u] * B_trust_environment[s_trust_environment' | s_trust_environment, u].
# Preference: C(o) = C_market[o_market] + C_trust_audit[o_trust_audit]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.4, 0.26, 0.34)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards movement toward a trusted protector with verified customer retention; epistemic value rewards security investment because its track record separates exposed, investing, and moat postures and reveals whether hardening converts into durable trust. Obscurity erodes trust, features distract before trust exists but leverage a moat once durable trust is established.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M24.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=16

## ActInfOntologyAnnotation

s_security=HiddenStateFactor0
s_trust_environment=HiddenStateFactor1
o_market=ObservationModality0
o_trust_audit=ObservationModality1
u=Action
A_market=LikelihoodMatrixModality0
A_trust_audit=LikelihoodMatrixModality1
B_security=TransitionMatrixFactor0
B_trust_environment=TransitionMatrixFactor1
C_market=PreferenceModality0
C_trust_audit=PreferenceModality1
D_security=PriorFactor0
D_trust_environment=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_security: action_next_state_previous_state
b_tensor_order_trust_environment: action_next_state_previous_state
num_timesteps: 16
gamma: 16.0

## Footer

Trust-Moat Investment Game v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M24 (Joel de la Garza: "Security is the New Moat").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
