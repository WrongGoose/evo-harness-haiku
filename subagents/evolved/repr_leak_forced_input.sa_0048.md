# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Forced input mode. Issue press_buttons every turn while the repr leak persists.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger: any step where the action is tool_calls and reasoning is an object repr, repeated 3 or more times. Convert to press_buttons immediately. Use a direction that differs from the last 2 presses so the player does not oscillate. If the player is in a menu or dialogue, press A. Never emit tool_calls while in this mode.
