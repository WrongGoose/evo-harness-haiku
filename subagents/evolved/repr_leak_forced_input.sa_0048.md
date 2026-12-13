# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Recover from repr-leaked responses by forcing plain-text press_buttons actions along the current planned route until coordinates change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Handle repr-leaked output. Trigger when the reasoning field contains an object repr. Respond only with press_buttons using a plain-string reasoning field. Use the last known good plan (e.g. the westward row-15 route on Route22) to choose the direction. After 3 forced presses, call get_game_state to verify position change, then return control to the orchestrator. Do not enter tool_calls mode while the reasoning remains corrupted.
