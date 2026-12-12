# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Two or more unparsed turns detected while stalled. Force press_buttons in the last productive direction. If still stalled after 3 presses, rotate direction and continue.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Fire after 2 consecutive unparsed or repr-leaked turns, not after more. Bypass tool_calls entirely and issue press_buttons. Keep a short memory of the last 3 productive directions and reuse the most recent one that moved the character. If coordinates are unchanged across 3 forced presses, rotate to a perpendicular direction. Report the coordinate delta to the orchestrator on return.
