# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak detected for multiple consecutive steps. Issue direct, unparsed-safe button presses to break the stall, and verify movement.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Repr-leak forced input. Trigger when the reasoning field contains 'ResponseAdapter object at' or any other '<... object at 0x...>' string for 3 consecutive steps, not just one. When triggered, issue plain press_buttons with a single direction each turn, alternate between two directions that are not blocked, and check coordinates via get_game_state after each press. Do not attempt to reason about the object repr. Return after coordinates change or after 6 presses.
