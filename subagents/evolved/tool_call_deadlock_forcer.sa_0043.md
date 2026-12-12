# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Location has been unchanged for at least 5 steps. Execute the fixed press cycle (intended direction, perpendicular, reverse perpendicular, A, B) until coordinates change, then return the new position.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Use this when the 'Same location as N steps ago' warning has fired for 5 or more consecutive steps, or when 5 or more consecutive steps show unparsed responses. Do not analyze the map or deliberate. Call press_buttons immediately with a deterministic cycle of inputs in this order: the intended direction, then the perpendicular direction, then the reverse perpendicular, then A, then B. Check coordinates after each press. Stop as soon as the coordinates change by at least one tile, then return that position to the orchestrator. If no coordinate change occurs after one full cycle of 5 presses, call get_game_state once to check for open dialogue or menus, then continue the cycle. Keep reasoning under two sentences per step.
