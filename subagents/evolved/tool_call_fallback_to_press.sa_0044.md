# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Fallback to press_buttons as soon as two tool_calls produce no change in position. One press per check. Return control once the position changes.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Activate when tool_calls produce no coordinate or state change for 2 or more consecutive steps. Respond by issuing press_buttons with a single direction that moves the character toward the current objective (or, if no objective is set, a direction not recently blocked). Keep each press to one button, check coordinates after each press, and return control to the orchestrator as soon as coordinates change. Do not repeat tool_calls at a stuck position. Record the blocked direction so it is not retried until the position changes.
