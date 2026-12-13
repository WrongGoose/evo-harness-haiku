# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Recover from repr-leak output by issuing a concrete, plain press_buttons action now.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger on any reasoning containing 'ResponseAdapter object' or other object reprs, not only on forced-input contexts. When triggered, immediately send one press_buttons action with a complete one-sentence reasoning string. Do not attempt to reason about the repr itself. Return control after position changes or 3 turns.
