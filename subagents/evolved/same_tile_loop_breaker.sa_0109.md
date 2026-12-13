# same_tile_loop_breaker

Triggers when the agent has been on the same coordinates for several consecutive steps or when responses are unparsed. It breaks the loop by testing each direction once from the current tile, recording which moves succeed or are blocked, and then choosing a new route.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Coords unchanged for 5+ steps in the same location. Force a different direction, clear dialogue, and escalate to replan after two failed triggers.

## Returns when

Return when the player's coordinates have changed and a verified direction is recorded, or when the 25-turn cap is reached with a blocked-tile list.

## Instructions

Same-tile loop breaker. Trigger when the agent's Coords are unchanged for 5 or more consecutive steps, regardless of whether the action is 'tool_calls' or a movement, and regardless of whether reasoning is readable. On trigger, do not repeat the previous input. Choose the direction least recently used and move 2 tiles, then press A and B to clear any dialogue. If the coords still have not changed after two triggers in the same location, return control and flag the location for replan_objectives.
