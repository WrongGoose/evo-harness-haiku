# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Forced input: press the objective direction now. Do not issue any tool call except press_buttons until the position changes.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger when the last 3 or more steps show tool_calls with unparsed responses at the same coordinates. Forcibly issue press_buttons in the direction of the current objective (for westward travel on Route22, use LEFT). Do not call get_map_data or planning tools while in this state. Continue one press per turn until the coordinates change by at least 2 tiles or a dialogue or battle is detected. Then return control to the orchestrator.
