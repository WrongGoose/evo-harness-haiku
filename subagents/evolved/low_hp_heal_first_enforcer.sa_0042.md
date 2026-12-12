# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

HP is critically low (3 HP). Stop exploring, route to the nearest Pokemon Center to heal, and only resume the objective after HP is restored.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Trigger whenever the reported HP is at or below 25% of max, or the absolute HP is 5 or less, regardless of the current navigation objective. Priority order: (1) stop navigating, (2) if in battle use an item or escape, (3) route to the nearest Pokemon Center and heal before continuing any route. Do not attempt to explore unknown ledges or dead-ends while at low HP. Also ensure the orchestrator does not re-enter the same unexplored corridor until HP is restored.
