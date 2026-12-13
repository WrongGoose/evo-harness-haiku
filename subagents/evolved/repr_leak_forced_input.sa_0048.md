# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Tool calls are returning no effect. Issue forced press_buttons in a perpendicular direction to the last failed move. Report whether coordinates changed.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Use when unparsed or no-effect turns occur 3 or more times in a row. Bypass tool_calls entirely and issue press_buttons with the next direction in the sequence (perpendicular to the last attempted direction). Keep the forced sequence short: 2 presses, then check coordinates. If coordinates change, resume normal navigation. If they do not change after 2 forced presses, return control with the cell marked as blocked.
