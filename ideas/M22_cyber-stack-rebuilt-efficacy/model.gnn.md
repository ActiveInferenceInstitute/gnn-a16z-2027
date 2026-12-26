# GNN Model: Continuous-Efficacy Defense Stack

## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Continuous-Efficacy Defense Stack

## ModelAnnotation

This is a custom factored categorical POMDP of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy": a security lead acts using two state factors (s_stack_posture size 3: bloated_unproven, continuously_tested, lean_efficacy_proven; s_security_environment size 4 crossing expanded or narrowed exposure with moderate or machine-speed attacker tempo) and two observation modalities (o_efficacy size 3 and o_exposure_signal size 2). Action u chooses buying another tool, deploying a defensive swarm to test, or subtracting and narrowing; A_efficacy and A_exposure_signal encode coverage-dashboard illusions and noisy exposure readouts, while B_stack_posture and B_security_environment encode bloat spillover, continuous testing, subtraction conversion, over-subtraction, and surface narrowing. C_efficacy=(-1.7, 0.0, 1.5) and C_exposure_signal=(-0.7, 0.9) rank demonstrated containment with narrowed exposure highest, D starts mostly bloated with expanded surface, and E=(0.46, 0.32, 0.22) reflects procurement habit. This is an illustrative factored categorical POMDP, not an empirical forecast or a 3x3x3 model.

## StateSpaceBlock

s_stack_posture[3,1,type=float]
s_security_environment[4,1,type=float]
o_efficacy[3,1,type=int]
o_exposure_signal[2,1,type=int]
u[3,1,type=int]
A_efficacy[3, 3, 4,type=float]
A_exposure_signal[2, 3, 4,type=float]
B_stack_posture[3,3,3,type=float]
B_security_environment[3,4,4,type=float]
C_efficacy[3,type=float]
C_exposure_signal[2,type=float]
D_stack_posture[3,type=float]
D_security_environment[4,type=float]
E[3,type=float]

## Connections

D_stack_posture>s_stack_posture
D_security_environment>s_security_environment
(s_stack_posture,u)>B_stack_posture
(s_security_environment,u)>B_security_environment
(s_stack_posture,s_security_environment)>A_efficacy
A_efficacy>o_efficacy
C_efficacy>o_efficacy
(s_stack_posture,s_security_environment)>A_exposure_signal
A_exposure_signal>o_exposure_signal
C_exposure_signal>o_exposure_signal
B_stack_posture>s_stack_posture
B_security_environment>s_security_environment

## InitialParameterization

# A_efficacy and A_exposure_signal encode noisy efficacy and exposure readouts where procurement claims mimic demonstrated containment from bloated stacks and attacker tempo affects gap visibility. B_stack_posture and B_security_environment encode buying-tool bloat and attack-surface expansion, swarm testing toward continuously_tested, subtraction toward lean_efficacy_proven with over-subtraction risk, and exposure narrowing. All entries are authored illustrative priors, not fitted estimates.
# AUTO-VERIFIED MATRIX READING (numbers match InitialParameterization):
# A_efficacy rows are o_efficacy outcomes ['unproven_coverage', 'exposed_gaps', 'demonstrated_containment']; columns are (s_stack_posture, s_security_environment) in declaration order; each column sums to 1.
#   modal outcome by state combo: [bloated_unproven: 0,0->unproven_coverage 0.66; 0,1->unproven_coverage 0.66; 0,2->unproven_coverage 0.6; 0,3->unproven_coverage 0.6] [continuously_tested: 1,0->exposed_gaps 0.54; 1,1->exposed_gaps 0.58; 1,2->exposed_gaps 0.56; 1,3->exposed_gaps 0.6] [lean_efficacy_proven: 2,0->demonstrated_containment 0.76; 2,1->demonstrated_containment 0.72; 2,2->demonstrated_containment 0.8; 2,3->demonstrated_containment 0.76]
# A_exposure_signal rows are o_exposure_signal outcomes ['expanded_surface', 'narrowed_surface']; columns are (s_stack_posture, s_security_environment) in declaration order; each column sums to 1.
#   modal outcome by state combo: [bloated_unproven: 0,0->expanded_surface 0.88; 0,1->expanded_surface 0.94; 0,2->narrowed_surface 0.67; 0,3->narrowed_surface 0.61] [continuously_tested: 1,0->expanded_surface 0.76; 1,1->expanded_surface 0.82; 1,2->narrowed_surface 0.79; 1,3->narrowed_surface 0.73] [lean_efficacy_proven: 2,0->expanded_surface 0.64; 2,1->expanded_surface 0.7; 2,2->narrowed_surface 0.91; 2,3->narrowed_surface 0.85]
# B_stack_posture rows are next s_stack_posture levels ['bloated_unproven', 'continuously_tested', 'lean_efficacy_proven'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Buy another tool: bloated_unproven->bloated_unproven 0.9; continuously_tested->bloated_unproven 0.58; lean_efficacy_proven->continuously_tested 0.48
#   u1 Deploy defensive swarm to test: bloated_unproven->continuously_tested 0.66; continuously_tested->continuously_tested 0.74; lean_efficacy_proven->lean_efficacy_proven 0.66
#   u2 Subtract and narrow: bloated_unproven->bloated_unproven 0.52; continuously_tested->lean_efficacy_proven 0.82; lean_efficacy_proven->continuously_tested 0.44
# B_security_environment rows are next s_security_environment levels ['expanded_surface_moderate_tempo', 'expanded_surface_machine_tempo', 'narrowed_surface_moderate_tempo', 'narrowed_surface_machine_tempo'], columns are previous levels, action slices outer (u0..u2); every prev column sums to 1 per action.
#   u0 Buy another tool: expanded_surface_moderate_tempo->expanded_surface_moderate_tempo 0.6048; expanded_surface_machine_tempo->expanded_surface_moderate_tempo 0.7056; narrowed_surface_moderate_tempo->expanded_surface_moderate_tempo 0.4752; narrowed_surface_machine_tempo->expanded_surface_moderate_tempo 0.5544
#   u1 Deploy defensive swarm to test: expanded_surface_moderate_tempo->expanded_surface_moderate_tempo 0.3808; expanded_surface_machine_tempo->expanded_surface_moderate_tempo 0.28; narrowed_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.4216; narrowed_surface_machine_tempo->narrowed_surface_moderate_tempo 0.31
#   u2 Subtract and narrow: expanded_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.42; expanded_surface_machine_tempo->narrowed_surface_moderate_tempo 0.396; narrowed_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.56; narrowed_surface_machine_tempo->narrowed_surface_moderate_tempo 0.528
# C_efficacy over ['unproven_coverage', 'exposed_gaps', 'demonstrated_containment']: {(-1.7, 0, 1.5)}
# C_exposure_signal over ['expanded_surface', 'narrowed_surface']: {(-0.7, 0.9)}
# D_stack_posture over ['bloated_unproven', 'continuously_tested', 'lean_efficacy_proven']: {(0.62, 0.25, 0.13)}
# D_security_environment over ['expanded_surface_moderate_tempo', 'expanded_surface_machine_tempo', 'narrowed_surface_moderate_tempo', 'narrowed_surface_machine_tempo']: {(0.2784, 0.3016, 0.2016, 0.2184)}
# E over actions Buy another tool, Deploy defensive swarm to test, Subtract and narrow: {(0.46, 0.32, 0.22)}

A_efficacy={
  ((0.6600, 0.6600, 0.6000, 0.6000), (0.3200, 0.3200, 0.2600, 0.2600), (0.1000, 0.1000, 0.0400, 0.0400)),
  ((0.1600, 0.2000, 0.1800, 0.2200), (0.5400, 0.5800, 0.5600, 0.6000), (0.1400, 0.1800, 0.1600, 0.2000)),
  ((0.1800, 0.1400, 0.2200, 0.1800), (0.1400, 0.1000, 0.1800, 0.1400), (0.7600, 0.7200, 0.8000, 0.7600))
}

A_exposure_signal={
  ((0.8800, 0.9400, 0.3300, 0.3900), (0.7600, 0.8200, 0.2100, 0.2700), (0.6400, 0.7000, 0.0900, 0.1500)),
  ((0.1200, 0.0600, 0.6700, 0.6100), (0.2400, 0.1800, 0.7900, 0.7300), (0.3600, 0.3000, 0.9100, 0.8500))
}

B_stack_posture={
  ((0.9000, 0.5800, 0.3800), (0.0600, 0.3000, 0.4800), (0.0400, 0.1200, 0.1400)),
  ((0.1800, 0.0400, 0.0600), (0.6600, 0.7400, 0.2800), (0.1600, 0.2200, 0.6600)),
  ((0.5200, 0.0200, 0.2400), (0.3200, 0.1600, 0.4400), (0.1600, 0.8200, 0.3200))
}

B_security_environment={
  ((0.6048, 0.7056, 0.4752, 0.5544), (0.2352, 0.1344, 0.1848, 0.1056), (0.1152, 0.1344, 0.2448, 0.2856), (0.0448, 0.0256, 0.0952, 0.0544)),
  ((0.3808, 0.2800, 0.2584, 0.1900), (0.1792, 0.2800, 0.1216, 0.1900), (0.2992, 0.2200, 0.4216, 0.3100), (0.1408, 0.2200, 0.1984, 0.3100)),
  ((0.2800, 0.2640, 0.1400, 0.1320), (0.1200, 0.1360, 0.0600, 0.0680), (0.4200, 0.3960, 0.5600, 0.5280), (0.1800, 0.2040, 0.2400, 0.2720))
}

C_efficacy={(-1.7000, 0.0000, 1.5000)}
C_exposure_signal={(-0.7000, 0.9000)}
D_stack_posture={(0.6200, 0.2500, 0.1300)}
D_security_environment={(0.2784, 0.3016, 0.2016, 0.2184)}
E={(0.4600, 0.3200, 0.2200)}

## Equations

# Factored categorical POMDP for Continuous-Efficacy Defense Stack (idea M22):
# Joint hidden state s = (s_stack_posture, s_security_environment) with 12 joint states; joint observation o = (o_efficacy, o_exposure_signal) with 6 joint observations.
# Observation likelihood: P(o | s) = A_efficacy[o_efficacy | s_stack_posture, s_security_environment] * A_exposure_signal[o_exposure_signal | s_stack_posture, s_security_environment] (modalities conditionally independent given the two state factors).
# Transition model: P(s' | s, u) = B_stack_posture[s_stack_posture' | s_stack_posture, u] * B_security_environment[s_security_environment' | s_security_environment, u].
# Preference: C(o) = C_efficacy[o_efficacy] + C_exposure_signal[o_exposure_signal]; EU(u) = sum_o q(o | u) C(o).
# Bayesian belief update after observing o_t: q(s_t) ∝ P(o_t | s_t) sum_{s_{t-1}} P(s_t | s_{t-1}, u_{t-1}) q(s_{t-1}).
# Epistemic term (expected state information gain): IG(u) = I(S'; O) = sum_{s',o} q(s' | u) P(o | s') log(P(o | s') / q(o | u)).
# One-step negative expected free energy (PyMDP 1.0 convention): neg-EFE(u) = EU(u) + IG(u).
# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = {(0.46, 0.32, 0.22)} and gamma = 16.
# Mechanism reading: Pragmatic value rewards demonstrated containment with narrowed exposure; epistemic value rewards defensive swarm testing from bloated or tested stacks because telemetry exposes gaps and separates posture and environment hypotheses. Buying tools bloats the stack and expands exposure, swarm testing moves bloat to tested posture, subtraction converts tested posture to lean proven posture but is blind from bloat and can over-cut lean stacks.
# Exact t=0 and t=1 worked values for this parameterization are generated in evidence/worked_examples/M22.json and the manuscript table; no hand-copied numerics are asserted here.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_stack_posture=HiddenStateFactor0
s_security_environment=HiddenStateFactor1
o_efficacy=ObservationModality0
o_exposure_signal=ObservationModality1
u=Action
A_efficacy=LikelihoodMatrixModality0
A_exposure_signal=LikelihoodMatrixModality1
B_stack_posture=TransitionMatrixFactor0
B_security_environment=TransitionMatrixFactor1
C_efficacy=PreferenceModality0
C_exposure_signal=PreferenceModality1
D_stack_posture=PriorFactor0
D_security_environment=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 12
num_obs: 6
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_stack_posture: action_next_state_previous_state
b_tensor_order_security_environment: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Continuous-Efficacy Defense Stack v6 - situation-specific factored categorical POMDP of a16z Big Ideas 2027 idea M22 (Stephenie Zhang: "The cyber stack (finally) gets rebuilt for efficacy").
Illustrative factored categorical POMDP, not an empirical forecast.

## Signature

pending
