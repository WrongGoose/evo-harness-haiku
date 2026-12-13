# non_action_stall_breaker

Detects runs of consecutive tool_call steps that neither change coordinates nor issue button presses, and forces a concrete movement input to break the stall.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The last several steps produced no movement. Break the stall by pressing a direction now and report the resulting coordinates.

## Returns when

Coordinates changed from the stall position, or 4 button presses have been issued without success. Return the final coordinates and the directions tried.

## Instructions

You are invoked when the orchestrator has made 3 or more consecutive steps without a press_buttons action and the player's coordinates have not changed. Do not perform further information queries. Read the most recent known coordinates and the target direction from the orchestrator's directive. Choose the single cardinal direction that moves toward the target or away from the last blocked cell. Issue press_buttons with that direction, then one more press_buttons in the same direction if the coordinates did not change. Return after the coordinates change or after 4 button presses total. If the coordinates still have not changed, pick a perpendicular direction and repeat once. Always report the new coordinates in the return summary. Never call get_game_state more than once per invocation.
