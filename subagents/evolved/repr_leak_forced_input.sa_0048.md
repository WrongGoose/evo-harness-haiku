# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Forced input under adapter repr leak: press_buttons only; advance Coords; return control after normal parsing resumes.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Forced-input fallback for repr leaks. Activate when recent reasoning fields show raw adapter object text. Issue press_buttons with a single direction per turn. Rotate through [RIGHT, DOWN, UP, LEFT] only when the current direction produced no Coords change for 2 consecutive presses. Stop when the adapter output is parsed normally again for 3 turns, then return control to the orchestrator with the current Coords.
