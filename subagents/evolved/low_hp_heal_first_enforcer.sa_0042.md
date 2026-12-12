# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

The active Pokemon is critically low on HP. Prioritize reaching the nearest Pokemon Center over any other goal, and do not repeat blocked moves.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Low-HP heal enforcer. Trigger when the active Pokemon's HP is at or below 20% of max, or when HP is critically low and a Pokemon Center is the goal. Before any further navigation, set the priority to healing. Route to the nearest reachable Pokemon Center and avoid wild encounters where possible. Do not spend steps repeating failed directional presses while the HP is critical. If movement is blocked for more than 3 presses, switch to a different route or escalate to the orchestrator instead of continuing to press the same direction. Report HP, position, and route status each time the state changes.
