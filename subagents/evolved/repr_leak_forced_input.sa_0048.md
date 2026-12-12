# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Multiple unparsed turns have occurred without movement. Force one press in the last successful direction and verify coordinates.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Use this when two or more consecutive turns return unparsed responses without movement. Send a forced press in the current travel direction (or the last successful direction). Check the coordinates on the next state. If they changed, continue with normal press_buttons turns. If they did not, switch to a perpendicular direction. Do not chain more than two unparsed turns before forcing a press.
