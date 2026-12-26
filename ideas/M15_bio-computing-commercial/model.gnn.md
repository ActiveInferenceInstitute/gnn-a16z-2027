## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Bio-Computing Validation Gate

## ModelAnnotation

A factored categorical Active Inference model of Guy Wuollet's bio-computing commercialization thesis, in which a platform or venture lead decides whether to stabilize cultures, validate in drug discovery, or scale toward a new architecture. State factor s_maturity distinguishes fragile_demo, viable_assay, and commercial_architecture while s_culture_health distinguishes oxidation_prone from microfluidic_stable, because living tissue viability and commercial stage vary semi-independently and can fail at any scale. Modalities o_commercial (viability_failure, validation_signal, commercial_traction) and o_culture (culture_unstable, culture_stable) are noisy: commercial scale still crashes 0.28 under oxidation-prone health, and viable assays rarely trace to traction (0.08-0.10). Actions are u[0] Stabilize cultures, u[1] Validate in drug discovery, and u[2] Scale toward new architecture. Log-preferences C_commercial = (-2.2, 0.3, 2.3) and C_culture = (-0.5, 0.4) reward commercial traction and stable cultures while penalizing viability failure; D_maturity = (0.62, 0.24, 0.14), D_culture_health = (0.74, 0.26), and E = (0.46, 0.24, 0.30) start mostly fragile/oxidation-prone with a maintenance habit; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_maturity[3,1,type=float]
s_culture_health[2,1,type=float]
o_commercial[3,1,type=int]
o_culture[2,1,type=int]
u[3,1,type=int]
A_commercial[3,3,2,type=float]
A_culture[2,3,2,type=float]
B_maturity[3,3,3,type=float]
B_culture_health[3,2,2,type=float]
C_commercial[3,type=float]
C_culture[2,type=float]
D_maturity[3,type=float]
D_culture_health[2,type=float]
E[3,type=float]

## Connections

D_maturity>s_maturity
(s_maturity,u)>B_maturity
B_maturity>s_maturity
D_culture_health>s_culture_health
(s_culture_health,u)>B_culture_health
B_culture_health>s_culture_health
(s_maturity,s_culture_health)>A_commercial
A_commercial>o_commercial
C_commercial>o_commercial
(s_maturity,s_culture_health)>A_culture
A_culture>o_culture
C_culture>o_culture

## InitialParameterization

# A_commercial[outcome, s_maturity, s_culture_health]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Viability_failure dominates fragile/oxidation states (0.78) and falls to 0.08 in commercial/stable; commercial_traction rises from 0.46 in commercial/oxidation to 0.76 in commercial/stable; validation_signal peaks in viable/stable 0.74 but leaks into commercial 0.16-0.26.
A_commercial={
 ((0.780, 0.580), (0.360, 0.160), (0.280, 0.080)),
 ((0.180, 0.340), (0.560, 0.740), (0.260, 0.160)),
 ((0.040, 0.080), (0.080, 0.100), (0.460, 0.760))
}

# A_culture[outcome, s_maturity, s_culture_health]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Stable readouts increase with microfluidic stability (0.50-0.88) but oxidation-prone viable/commercial states still look stable 0.36/0.42, while stable fragile demos still look unstable 0.50, making culture health a noisy standalone signal.
A_culture={
 ((0.880, 0.500), (0.640, 0.220), (0.580, 0.120)),
 ((0.120, 0.500), (0.360, 0.780), (0.420, 0.880))
}

# B_maturity[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: fragile_demo, viable_assay, commercial_architecture.
# Domain reading: Stabilize u[0] matures fragile->viable 0.54 and holds viable 0.66 but only maintains commercial 0.40; validate u[1] converts viable->commercial 0.52 but is premature from fragile (0.56 stays) and lets commercial drift back to viable 0.54; scale u[2] converts viable->commercial 0.68 but backfires on fragile (0.74 stays) and erodes commercial (commercial 0.34, viable 0.54).
B_maturity={
 ((0.380, 0.180, 0.180),(0.540, 0.660, 0.420),(0.080, 0.160, 0.400)),
 ((0.560, 0.080, 0.120),(0.340, 0.400, 0.540),(0.100, 0.520, 0.340)),
 ((0.740, 0.080, 0.240),(0.180, 0.240, 0.440),(0.080, 0.680, 0.320))
}

# B_culture_health[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: oxidation_prone, microfluidic_stable.
# Domain reading: Stabilize u[0] best builds microfluidic stability (oxidation->stable 0.70, stable->stable 0.86); validation helps moderately (0.46/0.74); scaling stresses cultures (oxidation->stable 0.32, stable->oxidation 0.30).
B_culture_health={
 ((0.300, 0.140),(0.700, 0.860)),
 ((0.580, 0.340),(0.420, 0.660)),
 ((0.680, 0.300),(0.320, 0.700))
}

# C_commercial[outcome] log-preferences over viability_failure, validation_signal, commercial_traction.
C_commercial={(-2.200, 0.300, 2.300)}

# C_culture[outcome] log-preferences over culture_unstable, culture_stable.
C_culture={(-0.500, 0.400)}

# D_maturity[state] prior over fragile_demo, viable_assay, commercial_architecture.
D_maturity={(0.620, 0.240, 0.140)}

# D_culture_health[state] prior over oxidation_prone, microfluidic_stable.
D_culture_health={(0.740, 0.260)}

# E[action] habit prior over Stabilize cultures, Validate in drug discovery, Scale toward new architecture.
E={(0.460, 0.240, 0.300)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_maturity, s_culture_health) and joint observation o = (o_commercial, o_culture).
# Generative factorization: P(o | s) = A_commercial[o_commercial | s_maturity,s_culture_health] * A_culture[o_culture | s_maturity,s_culture_health].
# Action-conditioned transitions: P(s' | s, u) = B_maturity[s_maturity' | s_maturity, u] * B_culture_health[s_culture_health' | s_culture_health, u].
# Observation log-preference (additive across modalities): C(o) = C_commercial[o_commercial] + C_culture[o_culture], with C_commercial = {(-2.200, 0.300, 2.300)}; C_culture = {(-0.500, 0.400)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.240, 0.300)} and gamma = 16.
# Mechanism: u[0] stabilization improves s_culture_health and matures fragile demos but cannot create traction alone; u[1] validation converts viable assays to commercial traction while relying on existing culture stability; u[2] scaling converts viable assays best but backfires on fragile/oxidation-prone states and erodes commercial architecture without maintenance.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M15.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_maturity=HiddenStateFactor0
s_culture_health=HiddenStateFactor1
o_commercial=ObservationModality0
o_culture=ObservationModality1
u=Action
A_commercial=LikelihoodMatrixModality0
A_culture=LikelihoodMatrixModality1
B_maturity=TransitionMatrixFactor0
B_culture_health=TransitionMatrixFactor1
C_commercial=PreferenceModality0
C_culture=PreferenceModality1
D_maturity=PriorFactor0
D_culture_health=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_maturity: action_next_state_previous_state
b_tensor_order_culture_health: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Bio-Computing Validation Gate v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M15; illustrative model, not an empirical forecast.

## Signature

pending
