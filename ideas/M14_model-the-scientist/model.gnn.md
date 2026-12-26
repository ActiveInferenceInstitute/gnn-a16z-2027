## GNNSection

ActInfFactored

## GNNVersionAndFlags

GNN v1

## ModelName

Scientist-Trace R&D Learner

## ModelAnnotation

A factored categorical Active Inference model of Lisha Li's 'model the scientist, not just the science' thesis, in which an R&D platform or AI-for-science lead invests across nature modeling, expert traces, closed-loop R&D, and lab instrumentation. State factor s_capability distinguishes nature_only, trace_apprentice, and closed_loop while s_lab_feedback distinguishes bottlenecked_lab from feedback_rich_program, because the same model can perform differently depending on whether experimental outcomes and expert grading feed back. Modalities o_outcome (physical_bottleneck, trace_progress, outcome_gain) and o_instrumentation (sparse_logs, rich_traces) are noisy; outcome gains can be confounded in nature-only states (0.10-0.14) and even closed-loop runners hit physical bottlenecks (0.36) when lab feedback is poor. Actions are u[0] Model nature only, u[1] Collect expert traces, u[2] Run closed-loop R&D, and u[3] Instrument lab and grade traces. Log-preferences C_outcome = (-2.3, 0.25, 2.4) and C_instrumentation = (-0.6, 0.45) rank outcome gains and rich traces over physical bottlenecks, with D_capability = (0.56, 0.26, 0.18), D_lab_feedback = (0.70, 0.30), and habit E = (0.46, 0.26, 0.18, 0.10) favoring nature modeling; this is an illustrative factored categorical POMDP, not an empirical forecast.

## StateSpaceBlock

s_capability[3,1,type=float]
s_lab_feedback[2,1,type=float]
o_outcome[3,1,type=int]
o_instrumentation[2,1,type=int]
u[4,1,type=int]
A_outcome[3,3,2,type=float]
A_instrumentation[2,3,2,type=float]
B_capability[4,3,3,type=float]
B_lab_feedback[4,2,2,type=float]
C_outcome[3,type=float]
C_instrumentation[2,type=float]
D_capability[3,type=float]
D_lab_feedback[2,type=float]
E[4,type=float]

## Connections

D_capability>s_capability
(s_capability,u)>B_capability
B_capability>s_capability
D_lab_feedback>s_lab_feedback
(s_lab_feedback,u)>B_lab_feedback
B_lab_feedback>s_lab_feedback
(s_capability,s_lab_feedback)>A_outcome
A_outcome>o_outcome
C_outcome>o_outcome
(s_capability,s_lab_feedback)>A_instrumentation
A_instrumentation>o_instrumentation
C_instrumentation>o_instrumentation

## InitialParameterization

# A_outcome[outcome, s_capability, s_lab_feedback]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Physical bottleneck dominates nature-only/bottlenecked (0.72) and still persists in closed_loop/bottlenecked (0.36); trace_progress peaks in trace_apprentice (0.52-0.54); outcome_gain reaches 0.76 only in closed_loop/feedback_rich but is confounded at 0.10-0.14 in nature-only states.
A_outcome={
 ((0.720, 0.600), (0.320, 0.180), (0.360, 0.080)),
 ((0.180, 0.260), (0.520, 0.540), (0.320, 0.160)),
 ((0.100, 0.140), (0.160, 0.280), (0.320, 0.760))
}

# A_instrumentation[outcome, s_capability, s_lab_feedback]: observations axis first, then all state factors in declaration order; every outcome distribution over axis 0 sums to 1.
# Domain reading: Rich traces rise with feedback-rich programs (0.48-0.92) and trace training (0.54/0.82), yet nature-only/bottlenecked still yields rich traces 0.16 and closed_loop/feedback_rich is not always rich (sparse 0.08), making logs a noisy signal of actual capability.
A_instrumentation={
 ((0.840, 0.520), (0.460, 0.180), (0.400, 0.080)),
 ((0.160, 0.480), (0.540, 0.820), (0.600, 0.920))
}

# B_capability[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: nature_only, trace_apprentice, closed_loop.
# Domain reading: Model nature u[0] traps nature_only (0.84) and erodes trace->nature 0.34, but consolidates closed_loop->closed 0.62; trace collection u[1] opens nature->trace 0.60 and sustains trace 0.60; closed-loop u[2] stalls from nature (0.70) but converts trace->closed 0.74 and erodes closed without modeling (closed->trace 0.46); instrumentation u[3] deepens trace (0.66) and supports closed loop (0.54).
B_capability={
 ((0.840, 0.340, 0.120),(0.110, 0.460, 0.260),(0.050, 0.200, 0.620)),
 ((0.260, 0.100, 0.120),(0.600, 0.600, 0.460),(0.140, 0.300, 0.420)),
 ((0.700, 0.080, 0.160),(0.220, 0.180, 0.460),(0.080, 0.740, 0.380)),
 ((0.660, 0.100, 0.140),(0.260, 0.660, 0.320),(0.080, 0.240, 0.540))
}

# B_lab_feedback[action, next_state, previous_state]: action slices outer, rows next, columns previous; each column sums to 1 per action. Levels: bottlenecked_lab, feedback_rich_program.
# Domain reading: Instrument/grade u[3] builds feedback_rich_program best (bottlenecked->rich 0.76, rich->rich 0.90); trace collection 0.54/0.78 and closed-loop 0.42/0.76 also help while nature-only neglects feedback (rich->bottlenecked 0.40).
B_lab_feedback={
 ((0.760, 0.400),(0.240, 0.600)),
 ((0.460, 0.220),(0.540, 0.780)),
 ((0.580, 0.240),(0.420, 0.760)),
 ((0.240, 0.100),(0.760, 0.900))
}

# C_outcome[outcome] log-preferences over physical_bottleneck, trace_progress, outcome_gain.
C_outcome={(-2.300, 0.250, 2.400)}

# C_instrumentation[outcome] log-preferences over sparse_logs, rich_traces.
C_instrumentation={(-0.600, 0.450)}

# D_capability[state] prior over nature_only, trace_apprentice, closed_loop.
D_capability={(0.560, 0.260, 0.180)}

# D_lab_feedback[state] prior over bottlenecked_lab, feedback_rich_program.
D_lab_feedback={(0.700, 0.300)}

# E[action] habit prior over Model nature only, Collect expert traces, Run closed-loop R&D, Instrument lab and grade traces.
E={(0.460, 0.260, 0.180, 0.100)}

## Equations

# Factored categorical POMDP with joint hidden state s = (s_capability, s_lab_feedback) and joint observation o = (o_outcome, o_instrumentation).
# Generative factorization: P(o | s) = A_outcome[o_outcome | s_capability,s_lab_feedback] * A_instrumentation[o_instrumentation | s_capability,s_lab_feedback].
# Action-conditioned transitions: P(s' | s, u) = B_capability[s_capability' | s_capability, u] * B_lab_feedback[s_lab_feedback' | s_lab_feedback, u].
# Observation log-preference (additive across modalities): C(o) = C_outcome[o_outcome] + C_instrumentation[o_instrumentation], with C_outcome = {(-2.300, 0.250, 2.400)}; C_instrumentation = {(-0.600, 0.450)}.
# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).
# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].
# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).
# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.
# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.260, 0.180, 0.100)} and gamma = 16.
# Mechanism: u[1] trace collection opens nature-only capability and u[3] instrumentation builds feedback-rich traces; u[2] closed-loop R&D converts trace_apprentice to closed_loop when feedback is rich but stalls from nature_only and erodes without new modeling; u[0] nature modeling traps early capability but consolidates mechanisms at closed_loop.
# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M14.json and the manuscript table.

## Time

Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation

s_capability=HiddenStateFactor0
s_lab_feedback=HiddenStateFactor1
o_outcome=ObservationModality0
o_instrumentation=ObservationModality1
u=Action
A_outcome=LikelihoodMatrixModality0
A_instrumentation=LikelihoodMatrixModality1
B_capability=TransitionMatrixFactor0
B_lab_feedback=TransitionMatrixFactor1
C_outcome=PreferenceModality0
C_instrumentation=PreferenceModality1
D_capability=PriorFactor0
D_lab_feedback=PriorFactor1
E=Habit

## ModelParameters

num_hidden_states: 6
num_obs: 6
num_actions: 4
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_capability: action_next_state_previous_state
b_tensor_order_lab_feedback: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer

Scientist-Trace R&D Learner v6.0.0 (factored categorical POMDP) - GNN representation of a16z Big Ideas 2027 idea M14; illustrative model, not an empirical forecast.

## Signature

pending
