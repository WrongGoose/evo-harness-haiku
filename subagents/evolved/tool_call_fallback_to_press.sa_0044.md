# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Trigger on the first unparsed tool response. Switch to press_buttons immediately and keep moving. Do not wait for a repeat count before falling back. Break the Route22 (3,10)/(3,11) loop first.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback handler for when tool_calls produce no effect. Trigger after the first unparsed or repr-leaking response, not after many repeats. Action: send press_buttons with a single button press. Verify the result by checking Coords or the screen state in get_game_state. Stay on press_buttons until the agent has made progress for at least 5 consecutive actions. Do not return control to tool_calls-based planning while coords are unchanged. Keep each press_buttons call short (one button) so each result is clearly visible. If the same tile persists after 4 presses in different directions, call get_map_data and choose a different route rather than repeating the same move.
