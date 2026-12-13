# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Replace unusable tool_calls with press_buttons in the objective direction. One retry at most.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback. When a tool_calls response is unusable (repr leak, empty reasoning, or no state change after the call), convert the next action to press_buttons using the same objective direction. Use one button per turn. Do not retry the failed tool_calls more than once. Resume normal tool_calls only after the position has changed on a press_buttons turn and the reasoning is valid again.
