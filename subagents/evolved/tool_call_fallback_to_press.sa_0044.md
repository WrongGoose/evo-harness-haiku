# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Tool calls are returning no effect. Use press_buttons for all movement until the position changes, and treat any non-moving direction as blocked.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Use this when tool_calls return unparsed or empty results for 2 or more steps in a row. Fall back to press_buttons for every action until 3 consecutive press_buttons calls change the coordinates or the game state. Do not re-verify tiles or count map characters between presses. Use the in-game result, not the map preview, as ground truth: if a direction does not change the coordinates, treat that tile as blocked (including ledges, which only permit jumping down) and mark it in blocked_direction_memory. Then pick another route toward the goal.
