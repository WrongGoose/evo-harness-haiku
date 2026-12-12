# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Low-HP guard: at HP under 25% with no battle active, navigate only toward the nearest Pokemon Center or heal item, in single steps, and avoid grass.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Priority rule: if any party Pokemon is at or below 25% HP and no battle is active, stop route progress and head to the nearest Pokemon Center before any other navigation. On Route 22 with a critically low HP party member, route toward the Route 22 gate and then Pewter Pokemon Center, moving in single press_buttons steps and checking coords after each step. Do not enter wild grass with HP under 25%. Use healing items if available before walking further.
