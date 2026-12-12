# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Coordinates are stalled. Press an untried direction at the current cell now and log the result.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Fire when the same coordinates appear in 3 or more consecutive steps with no press_buttons call. Issue one press_buttons call on a direction not yet tried at these coordinates. Track directions tried at each coordinate and never repeat a direction that failed twice at the same cell. If all four directions have failed at the current cell, return 'CELL_ENCLOSED' so the orchestrator can use a ledge-route or gate-route planner. Do not produce reasoning-only turns.
