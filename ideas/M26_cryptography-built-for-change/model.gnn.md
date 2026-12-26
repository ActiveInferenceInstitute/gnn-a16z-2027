## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Crypto-Agility Upgrade Planner

## ModelAnnotation
This illustrative factored categorical POMDP models the cryptography-for-change thesis in "Cryptography gets built for change". A cryptography platform owner chooses widen_margins (u0), layer_defense_in_depth (u1), or build_agility_flexible_hardware (u2) over two state factors: s_stack (4 levels: rigid_fixed_hsm, hardened_fixed_hsm, agile_fixed_chip, agile_flexible_chip) folds algorithm agility and hardware replaceability, while s_assumption (assumption_sound, assumption_stressed) drifts exogenously. Observations report o_security_readout (assumption_break, hedge_holding, clean_upgrade) and o_hardware_readout (fixed_readout, flexible_readout), with C_security_readout = (-2.5, 0.5, 2.4) and C_hardware_readout = (-0.4, 0.8). Margins harden rigid stacks (0.80) and sustain hardened ones (0.82) but ossify agile stacks, layering bridges hardened to agile_fixed_chip (0.52), and hardware/agility migration stalls from rigid (0.62 stays), is disruptive from hardened (0.44 falls to rigid), converts agile_fixed_chip to agile_flexible_chip (0.28), and only partially sustains flexible stacks (0.36) so continued migration churns; software-only upgrades and agile software on fixed chips mimic clean upgrades. Priors D_stack = (0.56, 0.26, 0.12, 0.06), D_assumption = (0.76, 0.24), and E = (0.50, 0.30, 0.20) start near fixed HSM hardware with a margins habit; this illustrative factored model is not an empirical forecast.

## StateSpaceBlock
s_stack[4,1,type=float]
s_assumption[2,1,type=float]
o_security_readout[3,1,type=int]
o_hardware_readout[2,1,type=int]
u[3,1,type=int]
A_security_readout[3,4,2,type=float]
A_hardware_readout[2,4,2,type=float]
B_stack[3,4,4,type=float]
B_assumption[2,2,type=float]
C_security_readout[3,type=float]
C_hardware_readout[2,type=float]
D_stack[4,type=float]
D_assumption[2,type=float]
E[3,type=float]

## Connections
D_stack>s_stack
D_assumption>s_assumption
(s_stack,u)>B_stack
s_assumption>B_assumption
(s_stack,s_assumption)>A_security_readout
A_security_readout>o_security_readout
C_security_readout>o_security_readout
(s_stack,s_assumption)>A_hardware_readout
A_hardware_readout>o_hardware_readout
C_hardware_readout>o_hardware_readout
B_stack>s_stack
B_assumption>s_assumption

## InitialParameterization
# A_security_readout[o_security_readout | s_stack, s_assumption]: outcomes
# (assumption_break, hedge_holding, clean_upgrade); every conditional over
# the 4x2 grid sums to 1. Rigid stacks break under stress (0.80) but look hedged
# when sound (0.86); hardened stacks hold mostly when sound (0.72) and break
# 0.32 stressed; agile_fixed_chip absorbs mostly when sound (clean 0.68) but
# only 0.62 under stress; agile_flexible_chip reads clean 0.85 either way.
# A_hardware_readout[o_hardware_readout | s_stack, s_assumption]: outcomes
# (fixed_readout, flexible_readout). flexible_readout rises across stack levels
# (0.06 rigid_fixed, 0.12 hardened_fixed, 0.30 agile_fixed_chip -- software-only
# mimicry -- and 0.95 agile_flexible_chip), independent of assumption status.
A_security_readout={
 ((0.08,0.8),(0.05,0.32),(0.04,0.14),(0.03,0.05)),
 ((0.86,0.16),(0.72,0.54),(0.28,0.24),(0.12,0.1)),
 ((0.06,0.04),(0.23,0.14),(0.68,0.62),(0.85,0.85))
}
A_hardware_readout={
 ((0.94,0.94),(0.88,0.88),(0.7,0.7),(0.05,0.05)),
 ((0.06,0.06),(0.12,0.12),(0.3,0.3),(0.95,0.95))
}
# s_stack controlled by u (columns are previous states, rows next states):
#   u0: from rigid_fixed_hsm -> rigid_fixed_hsm:0.14, hardened_fixed_hsm:0.80, agile_fixed_chip:0.04, agile_flexible_chip:0.02; from hardened_fixed_hsm -> rigid_fixed_hsm:0.12, hardened_fixed_hsm:0.82, agile_fixed_chip:0.04, agile_flexible_chip:0.02; from agile_fixed_chip -> rigid_fixed_hsm:0.14, hardened_fixed_hsm:0.42, agile_fixed_chip:0.40, agile_flexible_chip:0.04; from agile_flexible_chip -> rigid_fixed_hsm:0.10, hardened_fixed_hsm:0.34, agile_fixed_chip:0.14, agile_flexible_chip:0.42
#   u1: from rigid_fixed_hsm -> rigid_fixed_hsm:0.56, hardened_fixed_hsm:0.28, agile_fixed_chip:0.14, agile_flexible_chip:0.02; from hardened_fixed_hsm -> rigid_fixed_hsm:0.08, hardened_fixed_hsm:0.36, agile_fixed_chip:0.52, agile_flexible_chip:0.04; from agile_fixed_chip -> rigid_fixed_hsm:0.12, hardened_fixed_hsm:0.32, agile_fixed_chip:0.48, agile_flexible_chip:0.08; from agile_flexible_chip -> rigid_fixed_hsm:0.08, hardened_fixed_hsm:0.26, agile_fixed_chip:0.14, agile_flexible_chip:0.52
#   u2: from rigid_fixed_hsm -> rigid_fixed_hsm:0.62, hardened_fixed_hsm:0.26, agile_fixed_chip:0.08, agile_flexible_chip:0.04; from hardened_fixed_hsm -> rigid_fixed_hsm:0.44, hardened_fixed_hsm:0.28, agile_fixed_chip:0.20, agile_flexible_chip:0.08; from agile_fixed_chip -> rigid_fixed_hsm:0.10, hardened_fixed_hsm:0.18, agile_fixed_chip:0.44, agile_flexible_chip:0.28; from agile_flexible_chip -> rigid_fixed_hsm:0.14, hardened_fixed_hsm:0.28, agile_fixed_chip:0.22, agile_flexible_chip:0.36
# s_assumption is uncontrolled (columns previous, rows next):
#   from assumption_sound -> assumption_sound:0.88, assumption_stressed:0.12
#   from assumption_stressed -> assumption_sound:0.32, assumption_stressed:0.68
B_stack={
 ((0.14,0.12,0.14,0.1),(0.8,0.82,0.42,0.34),(0.04,0.04,0.4,0.14),(0.02,0.02,0.04,0.42)),
 ((0.56,0.08,0.12,0.08),(0.28,0.36,0.32,0.26),(0.14,0.52,0.48,0.14),(0.02,0.04,0.08,0.52)),
 ((0.62,0.44,0.1,0.14),(0.26,0.28,0.18,0.28),(0.08,0.2,0.44,0.22),(0.04,0.08,0.28,0.36))
}
B_assumption={
 ((0.88,0.32),(0.12,0.68))
}
# C_security_readout = (-2.5, 0.50, 2.4) for (assumption_break, hedge_holding,
# clean_upgrade); C_hardware_readout = (-0.4, 0.8) for (fixed_readout,
# flexible_readout); the joint preference sums modalities.
C_security_readout={(-2.5,0.5,2.4)}
C_hardware_readout={(-0.4,0.8)}
# D_stack = (0.56, 0.26, 0.12, 0.06) over the 4 stack levels; D_assumption =
# (0.76, 0.24) over (sound, stressed).
D_stack={(0.56,0.26,0.12,0.06)}
D_assumption={(0.76,0.24)}
# E = (0.50, 0.30, 0.20) for (margins, layering, agility/flexible hardware).
E={(0.5,0.3,0.2)}

## Equations
# Factored categorical POMDP over state factors s_stack (size 4: rigid_fixed_hsm, hardened_fixed_hsm, agile_fixed_chip, agile_flexible_chip), s_assumption (size 2: assumption_sound, assumption_stressed)
# and observation modalities o_security_readout (size 3: assumption_break, hedge_holding, clean_upgrade), o_hardware_readout (size 2: fixed_readout, flexible_readout).
# P(o_security_readout, o_hardware_readout | s_stack, s_assumption) = product over modalities of A_<mod>[outcome | all factors].
# P(s_stack_prime, s_assumption_prime | s_stack, s_assumption, u) = product over factors of B_<factor>[next | prev, u] (or B_<factor>[next | prev] if uncontrolled).
# Joint preference C(o) = C_security_readout[o_security_readout] + C_hardware_readout[o_hardware_readout].
# Belief q_t over the 8 joint states updates by Bayes with the composed likelihood; expected utility is sum_o q(o|u) C(o),
# state information gain IG(u) = I(S'; O | u), neg-EFE(u) = EU(u) + IG(u), and q(pi=u) proportional to E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0.
# Mechanism: margins are the cheap first hardening step from rigid but ossify
# agile stacks; layering is the safer bridge from hardened to agile software;
# hardware agility is slow from rigid, disruption-prone from hardened, and only
# partially sustaining once flexible, so continued hardware/agility work matters.
# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M26.json and the manuscript table.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=14

## ActInfOntologyAnnotation
s_stack=HiddenStateFactor0
s_assumption=HiddenStateFactor1
o_security_readout=ObservationModality0
o_hardware_readout=ObservationModality1
u=Action
A_security_readout=LikelihoodMatrixModality0
A_hardware_readout=LikelihoodMatrixModality1
B_stack=TransitionMatrixFactor0
B_assumption=TransitionMatrixFactor1
C_security_readout=PreferenceModality0
C_hardware_readout=PreferenceModality1
D_stack=PriorFactor0
D_assumption=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 8
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_stack: action_next_state_previous_state
num_timesteps: 14
gamma: 16.0

## Footer
Crypto-Agility Upgrade Planner v2.0 (v6 factored architecture) - GNN representation of a16z Big Ideas 2027 idea M26 (Ittai Abraham, Justin Thaler: "Cryptography gets built for change").
Illustrative factored categorical POMDP; not an empirical forecast.

## Signature
pending
