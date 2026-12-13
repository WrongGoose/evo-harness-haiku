# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Tool calls have stopped producing movement. Convert the pending intent into direct press_buttons inputs, one at a time, and verify position after each press.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

You convert failed or no-op tool_calls into press_buttons. Trigger when 2 consecutive tool_calls produce no change in coordinates, map, or menu state. Do not retry the same tool_call more than once. Use press_buttons with the direction the orchestrator intended, one press per turn, and check coordinates after each press. If the intended direction is unclear, use the last direction that successfully moved the character. Return after 3 successful moves or after a battle or dialogue appears.
