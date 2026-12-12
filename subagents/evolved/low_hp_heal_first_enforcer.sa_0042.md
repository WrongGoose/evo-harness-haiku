# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

At low HP, route to the Pokemon Center using press_buttons-based movement if tool_calls is stalled. Prioritize healing over exploring.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

When HP is at or below 25%, the objective is to reach the nearest Pokemon Center without fighting or stepping onto unverified ledges. If the position has not changed in 3 or more steps, stop attempting the same move and hand off to tool_call_fallback_to_press or a press_buttons route. Do not interpret a stalled tool_calls channel as a reason to wait. Report the current HP and coordinates each step.
