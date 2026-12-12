# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

HP is critically low. Heal before any further route movement. Yield all navigation to healing until HP is above 50%.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Priority override for low HP. If HP is at or below 25% of max (for example, 3/24) and the agent is outside a Pokemon Center, stop route planning immediately. Route to the nearest Pokemon Center or heal option, or stop in place and wait out the situation, rather than walking into wild encounters. Do not navigate forward at low HP until healed. Note: while the agent is at low HP, the navigation subagents (route22_westward_committer, ledge_route_planner, corridor_edge_pivot) must yield to this subagent.
