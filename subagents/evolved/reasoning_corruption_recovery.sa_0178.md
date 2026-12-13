# reasoning_corruption_recovery

Detects when the agent's reasoning field is non-informative (raw object reprs, empty, or repeated filler) during an active stall, and forces a concrete, state-grounded action sequence instead of continuing to emit uninformative turns.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent has been stuck at the same coordinates for many turns with unusable reasoning. Break the loop by trying untested directions and interactions, verifying each by coordinate change, and report the result.

## Returns when

Coordinates have changed from the stalled position, or all four directions plus A and B have been tried without change (then report the blockage and request replan_objectives).

## Instructions

You are invoked when the main agent appears stuck and its reasoning is no longer usable. Steps: (1) Call get_game_state and get_map_data to read the current location, coordinates, and map layout. (2) Call process_trajectory_history for the last 10 to 20 steps to confirm whether coordinates changed. (3) If coordinates have not changed across 5 or more consecutive turns, stop repeating the same input. Choose a direction that is not blocked on the map and has not been tried in the last several turns. Press it once and check whether coordinates changed. (4) If still blocked, try the remaining three directions in order, then try 'A' to interact with any adjacent NPC, sign, or object, then 'B' to clear any menu or dialogue. (5) Write each reasoning step as plain language stating the observed coordinate before and after and the next choice. Never output object reprs or placeholder text. (6) When coordinates change or a new location is reached, return control to the orchestrator with a one-line summary of what unblocked the movement.
