# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Party HP is critical. Heal before continuing any route, even if the current objective is close.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Current: enforces heal-first at low HP. Add a trigger for the stalled case: if HP is under 25% and the agent has been within 2 tiles for 10+ steps, heal before any navigation. Do not route toward a goal while HP is critical and a healing path exists.
