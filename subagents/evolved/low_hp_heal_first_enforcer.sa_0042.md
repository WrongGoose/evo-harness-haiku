# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Prioritize restoring HP above 50% before any further movement. Escape battles when HP is critical.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Trigger when HP is below 25% of max in any context, including immediately after a battle ends and during overworld walking. Do not walk, explore, or start new battles until HP is restored. In battle with HP below 25%, prefer RUN if it is available. When escape is not possible, use a healing item if one is in the bag. Otherwise head to the nearest Pokemon Center using get_map_data. Do not spend more than two turns navigating a battle cursor without pressing A.
