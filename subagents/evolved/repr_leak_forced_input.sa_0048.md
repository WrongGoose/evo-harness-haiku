# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Stuck at Route22 (10,14) for 50 steps with unparsed responses. Force movement immediately: press left, then up, and confirm each call changes state.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Use when the orchestrator's last several steps show the same coordinates with unparsed or repr-leaked reasoning. Your only job is to produce valid press_buttons calls. Do not call get_map_data, get_game_state, or run_code during this subagent's turns, because those spend budget without moving the player. Send the escape sequence ['left' x6, 'up' x2] first. If the position is unchanged after 3 presses, switch to ['up','right','up','left'] to test for a gap in row 13. Return when the coordinates change or after 10 presses.
