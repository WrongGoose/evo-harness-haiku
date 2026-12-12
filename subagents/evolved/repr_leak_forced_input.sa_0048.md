# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous turn's response was not parsed (reasoning shows a ResponseAdapter repr). Issue press_buttons now with a direction toward the current navigation goal (for Route22 at (4,14), continue toward Viridian City, moving UP/north through the walkable row) and do not emit tool_calls until the coords change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger: any reasoning field containing 'ResponseAdapter object at' or any other Python object repr, or any tool_calls action with no change in coords/location/context across 2 consecutive steps. Action: immediately issue press_buttons with a single concrete direction or A, without emitting further tool_calls. Do not reason first. If the last successful press moved the player, repeat that same direction until movement stops. Return to normal play after the first press that changes coords. Never send more than 2 consecutive tool_calls while the reasoning field is a repr leak.
