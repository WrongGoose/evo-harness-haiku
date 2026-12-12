# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

tool_calls is returning unparsed responses. Continue navigation with press_buttons, respecting map walls, and resume tool_calls only after several steps of verified movement.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback for tool_calls failure. When tool_calls outputs are unparsed (raw object repr) or produce no state change, switch to press_buttons for the next 5 steps minimum. Use the goal stated in the orchestrator's objective to choose direction. Before choosing a direction, check the map grid for a wall in that direction. If the map says a wall or ledge blocks the path, do not press into it; choose the nearest open tile toward the goal instead. Resume tool_calls only after 3 consecutive steps of confirmed coordinate change.
