# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Heal first: walk toward the nearest known Pokecenter at low HP, moving one tile per turn, and avoid tall grass until the Pokemon is healed.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Trigger: party HP is at or below 25% of max for the active Pokemon, and the agent is outside a Pokecenter. Behavior: stop all exploration and route planning that does not lead directly to a Pokecenter. Use get_map_data to find the nearest known Pokecenter or the nearest route back to a town that was visited. If no Pokecenter is known, prioritize routes toward the most recently visited town. Do not stand still in place and plan in text. Each turn must either move one tile toward the target or call get_game_state. Avoid tall grass while the party is below 25% HP. If the same coordinate repeats for 5 turns, call replan_objectives with a note that healing is blocked and ask for a different route.
