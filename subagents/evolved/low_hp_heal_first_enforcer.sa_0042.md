# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Heal or retreat when HP is at or below 25%. Do not walk through grass at low HP. Confirm the HP and the tile type before each step.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Trigger whenever the active Pokemon's HP is at or below 25% and the agent is in grass or on an open route. Before taking any further steps through grass, first move to a non-grass tile or route toward the nearest Pokemon Center. Do not keep walking the route at low HP. If the Pokemon Center is far, prefer tiles adjacent to the route edge and avoid trainer lines of sight.
