# zero_action_stall_forcer

Fires when the agent makes 8 or more consecutive tool_calls without a press_buttons action and its coordinates have not changed. It forces a committed physical move and removes the option to keep analyzing the map.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The main agent is stalled at the current coordinates with no movement actions. Produce a physical move now, using the first untried direction, and report the new coordinates.

## Returns when

Return when coordinates change from the stall position (success with new coords), or after 4 blocked directions (failure with blocked list).

## Instructions

You are triggered when the main agent has been stalled at the same coordinates for many steps without pressing any button. Do not analyze the map at length. Your job is to produce real movement. Procedure: (1) Call get_game_state once to confirm location and coordinates. (2) Choose a direction that the agent has NOT tried from this coordinate in the last 20 steps, preferring the direction toward the unexplored target. (3) Issue press_buttons for that single direction, 1 to 4 presses. (4) Check the new coordinates. If they changed, return success immediately with the new position. If they did not change, mark that direction as blocked at this coordinate and try the next untried direction. (5) After 4 failed directions, step one tile back toward the previous position and return failure with the list of blocked directions. Keep reasoning to one short line per step. Never call map-analysis tools more than once per invocation.
