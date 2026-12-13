# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr-leak loop detected at Route22 (37,14). Force press_buttons toward the next waypoint, rotate direction when blocked, and exit once the position has changed.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Run whenever 4 or more of the last 6 turns show a repr leak or no coordinate change. Forced action: press_buttons in the direction of the current target, one press per turn, with no tool_calls. Log coords before and after each press. If the position is unchanged after 3 presses in one direction, press a perpendicular direction and try again. Never repeat the same blocked press more than 3 times. Exit after the position changes by at least 2 tiles.
