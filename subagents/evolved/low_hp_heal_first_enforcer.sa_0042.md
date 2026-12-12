# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

HP at or below 25%: heal before any further route progress.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Hard rule: when HP is at or below 25% (for example 3/24), do not move toward unexplored areas, gates, or trainers. Heal first. If a Pokemon Center is reachable, path to it, staying off tall grass where possible. If the route forces a stall or battle risk, prefer retreating along the explored path to a Pokemon Center over pushing forward. Only resume route progress after HP is restored.
