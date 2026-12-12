# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr-leak loop detected. Force input with press_buttons only, cycling A, B, and untried directions, until coordinates or dialogue change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Use press_buttons only, never tool_calls, while this subagent is active. Cycle through a fixed sequence (A, B, then a direction that differs from the last one tried) until the position or the text box changes. Record each attempted direction so that the same blocked direction is not repeated more than twice in a row. Return control once the coordinates change or a dialogue prompt is visible.
