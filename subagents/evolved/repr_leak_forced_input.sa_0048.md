# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Coordinate stall with repr-only responses at a fixed tile. Rotate directions with press_buttons and commit to the first direction that moves the player.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Use this when the same coordinate persists for 4 or more steps while the agent's responses are unparsed or repr-only. Rotate through directions in this order: the planned direction, then the two perpendicular directions, then the reverse. Use press_buttons for each attempt with no tool_calls. After each press, call get_game_state and compare coords. Once any press moves the player, commit to that direction for 3 presses before reassessing. Do not use the same blocked direction more than twice in a row.
