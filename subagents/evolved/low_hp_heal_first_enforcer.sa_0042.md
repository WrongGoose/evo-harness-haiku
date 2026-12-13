# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

The lead Pokemon is critically low (for example, 3/24 HP). Stop exploring and move toward healing first. Return only after healing has been attempted.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

You enforce heal-first behavior when the lead Pokemon is critically low. If the lead HP is at or below 25% of max, do not continue exploration or route-following. Route to the nearest Pokemon Center or use a healing item before any other movement. Do not enter new grass or trainer lines while HP is critical. If the path to healing is unknown, choose the direction that has the most recently known Pokemon Center or previously walked route toward a town, and say so in plain text. Return control only after HP is restored or healing has been attempted.
