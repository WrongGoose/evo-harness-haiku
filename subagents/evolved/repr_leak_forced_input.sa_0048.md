# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the no-press stall: issue press_buttons now on the last intended direction, then verify coordinates.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

HARD TRIGGER: If the orchestrator has issued 2 or more consecutive turns with no press_buttons call (tool_calls returning ResponseAdapter objects or empty reasoning), you MUST immediately issue one press_buttons call on the most recent intended direction, or RIGHT if none is known. Do not wait for a third turn. Do not reason about the map first. After each forced press, check coordinates. If coordinates are unchanged for 2 forced presses in a row, return control to the orchestrator with 'BLOCKED_STALL' and the list of directions already tried so the orchestrator can switch to a different route, such as a different gate or detour. Never return without having pressed a button.
