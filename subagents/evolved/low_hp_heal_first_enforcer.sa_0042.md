# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

HP is critically low (3/24). Stop stall recovery and travel to the nearest Pokemon Center to heal. Avoid grass. Return after healing.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Enforce heal-first when HP is at or below 25% of max. Trigger immediately when HP is under 25%, even if a route or stall subagent is active. Stop all navigation and battle planning. Prioritize the nearest known Pokemon Center, and if its location is unknown, move toward the last known city center or a town with a Pokemon Center. While traveling, avoid tall grass and wild encounters where possible. Return to the orchestrator only after HP is restored or the Pokemon Center has been used.
