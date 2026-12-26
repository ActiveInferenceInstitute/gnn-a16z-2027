## GNNSection
ActInfFactored

## GNNVersionAndFlags
GNN v1

## ModelName
Factored Template Example

## ModelAnnotation
A custom-named factored categorical POMDP authoring template with two state factors (s_cost size 2, s_supply size 3), two observation modalities (o_price size 2, o_yield size 2), one control factor u with three actions, and action-conditioned factor transitions. Every matrix is an authored illustrative prior; this is not an empirical forecast. Replace factor names, sizes, levels, matrices, and prose with a situation-specific model.

## StateSpaceBlock
s_cost[2,1,type=float]
s_supply[3,1,type=float]
o_price[2,1,type=int]
o_yield[2,1,type=int]
u[3,1,type=int]
A_price[2,2,3,type=float]
A_yield[2,2,3,type=float]
B_cost[3,2,2,type=float]
B_supply[3,3,3,type=float]
C_price[2,type=float]
C_yield[2,type=float]
D_cost[2,type=float]
D_supply[3,type=float]
E[3,type=float]

## Connections
D_cost>s_cost
D_supply>s_supply
(s_cost,u)>B_cost
(s_supply,u)>B_supply
(s_cost,s_supply)>A_price
(s_cost,s_supply)>A_yield
A_price>o_price
A_yield>o_yield
C_price>o_price
C_yield>o_yield
B_cost>s_cost
B_supply>s_supply

## InitialParameterization
# A_<modality>[outcome, state_factor0, state_factor1, ...]: outcomes across each
# conditional row sum to 1 for every parent-state combination.
A_price={
 ((0.82,0.66,0.30),(0.55,0.25,0.12)),
 ((0.18,0.34,0.70),(0.45,0.75,0.88))
}
A_yield={
 ((0.75,0.40,0.55),(0.35,0.20,0.45)),
 ((0.25,0.60,0.45),(0.65,0.80,0.55))
}

# B_<factor>[action, next_state, previous_state]: action slices outer, rows next
# state, columns previous state; every previous-state column sums to 1 per action.
# An uncontrolled factor may instead use one 2D matrix (wrapped once in braces),
# e.g. B_cost={ ((0.82,0.30),(0.18,0.70)) }.
B_cost={
 ((0.82,0.30),(0.18,0.70)),
 ((0.60,0.20),(0.40,0.80)),
 ((0.45,0.10),(0.55,0.90))
}
B_supply={
 ((0.80,0.25,0.05),(0.15,0.60,0.15),(0.05,0.15,0.80)),
 ((0.60,0.15,0.05),(0.30,0.60,0.20),(0.10,0.25,0.75)),
 ((0.40,0.10,0.05),(0.35,0.50,0.25),(0.25,0.40,0.70))
}

# C_<modality>[outcome]: log-preferences per modality (summed across modalities
# by the renderer); D_<factor>[state]: prior per factor; E[action]: habit prior.
C_price={(1.2,-0.8)}
C_yield={(0.8,-0.4)}
D_cost={(0.65,0.35)}
D_supply={(0.5,0.3,0.2)}
E={(0.4,0.35,0.25)}

## Equations
# Factored categorical POMDP:
# P(o_price, o_yield | s_cost, s_supply) = A_price[o_price|s_cost,s_supply] * A_yield[o_yield|s_cost,s_supply]
# P(s_cost', s_supply' | s_cost, s_supply, u) = B_cost[s_cost'|s_cost,u] * B_supply[s_supply'|s_supply,u]
# C(o) = C_price[o_price] + C_yield[o_yield]
# q(s_t) is the joint belief over the Cartesian product of state factors.

## Time
Dynamic
DiscreteTime=t
ModelTimeHorizon=12

## ActInfOntologyAnnotation
s_cost=HiddenStateFactor0
s_supply=HiddenStateFactor1
o_price=ObservationModality0
o_yield=ObservationModality1
u=Action
A_price=LikelihoodMatrixModality0
A_yield=LikelihoodMatrixModality1
B_cost=TransitionMatrixFactor0
B_supply=TransitionMatrixFactor1
C_price=PreferenceModality0
C_yield=PreferenceModality1
D_cost=PriorFactor0
D_supply=PriorFactor1
E=Habit

## ModelParameters
num_hidden_states: 6
num_obs: 4
num_actions: 3
num_factors: 2
num_modalities: 2
num_control_factors: 1
b_tensor_order_cost: action_next_state_previous_state
b_tensor_order_supply: action_next_state_previous_state
num_timesteps: 12
gamma: 16.0

## Footer
Factored Template Example v1. Illustrative 3x3x3-replacement template; not an empirical forecast.

## Signature
pending
