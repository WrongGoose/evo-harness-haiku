# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

When the reasoning is an unparsed object repr, press the direction of current travel without any other tool calls.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Handles turns where the reasoning field is a raw object repr instead of text. On such a turn you must still issue a press_buttons call in the direction the last successful press moved you, or in the direction of the current objective if no prior direction exists. Do not emit a turn with no press and no state check. If the coordinates changed since the last turn, keep the same direction. Keep reasoning short and in plain text.
