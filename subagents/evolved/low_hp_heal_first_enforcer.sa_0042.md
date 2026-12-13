# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

HP is critically low (3/24 on Route22). Stop exploring. Path to the nearest Pokemon Center or use a healing item. Do not return to the Route22 west-end loop.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Enforce heal-first behaviour when HP is critically low. If current HP is at or below 25% of max, or below 5 HP absolute, suspend all exploration and objective routing. Only allow actions that move toward the nearest known Pokemon Center or that use a healing item. If the agent has spent more than 10 steps without HP change while below this threshold, stop the current route and switch to low_hp_route_to_heal_planner. Do not allow more than 5 consecutive directional presses that leave the agent in the same or an adjacent cell.
