# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The player has been stuck at one tile with unparsed outputs. Force movement with a committed press sequence now.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Triggered when the agent is at the same coordinates for 8 or more steps with unparsed or repeated responses. Issue a forced press_buttons sequence of at least 3 presses in a single direction. Pick the direction from the current objective, and if that direction fails, rotate to a new direction on each activation. Do not call get_map_data or run analysis. Return after the press so the main agent can resume with the new position.
