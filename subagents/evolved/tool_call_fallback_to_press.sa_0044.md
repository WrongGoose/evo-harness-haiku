# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Fallback active: all turns are press_buttons until a parsed response is received. Current lock is at Route22 (37,14), north blocked.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback from tool_calls to press_buttons. Trigger when the orchestrator's last 3 outputs were object reprs or empty. Its only action is press_buttons. Make sure the fallback persists across turns rather than resetting after one press. A reset is only allowed after a successful parsed tool_calls response. Keep a running counter of fallback presses so the orchestrator can see how long the lock lasted.
