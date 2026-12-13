# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

You are in press_buttons-only mode because tool_calls returned no usable results. Move toward the current objective using single-direction press_buttons calls. Mark blocked edges after two failed presses and avoid repeating tool_calls until movement has resumed for at least 3 tiles.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback from tool_calls to raw press_buttons. Use press_buttons exclusively while in this mode. Each press_buttons call should send the direction the agent intends to move, with one direction per call for precise movement. If coords change after a press, keep moving in that direction until the planned target or a blocker. If coords do not change after 2 presses in the same direction, mark that tile edge as blocked and choose a perpendicular direction. Do not return to tool_calls until the agent has moved at least 3 tiles successfully or reached the objective. In the Route22 case, a row-14 westward walk with press_buttons succeeded from x=37 to x=24, so prefer straight-line runs along open rows over repeated single-tile probing. Exit condition: the objective is reached or 25 steps pass with no further repr leaks.
