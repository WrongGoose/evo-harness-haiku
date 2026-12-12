# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Stop tool_calls while responses are unparsed. Drive movement with press_buttons only and confirm each step by a coordinate change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

When the previous 2 or more responses were unparsed, stop using tool_calls entirely. Send press_buttons directly with a single direction per call, and confirm progress through the coordinates in the next state. Once two consecutive responses parse and the coordinates have changed, release control.
