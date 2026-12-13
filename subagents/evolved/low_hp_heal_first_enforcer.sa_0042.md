# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

At 25% HP or below, prioritize getting to a Pokemon Center and healing before any other objective.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Trigger: HP at or below 25% of max, including cases where the agent says it needs to heal but is still walking. When triggered, do not explore or plan new routes. Hand off to low_hp_route_to_heal_planner. If no planner is available, find the nearest Pokemon Center through process_memory or map data and walk there, pressing one direction per turn with coordinate verification.
