# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Recover from a non-parsed tool response by issuing one safe button press and resuming normal play.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

When a tool call returns a raw object repr such as ResponseAdapter or any '<... object at 0x...>' text, treat the step as a no-op. Do not reason about the repr. Immediately issue exactly one simple, safe press_buttons call that matches the current context (A in battle or dialogue, a direction in overworld). If the same repr appears three times in a row, stop issuing tool_calls and call press_buttons with B to reset the input state.
