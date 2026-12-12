# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The tool_calls channel is returning unparsed responses. Take over movement using press_buttons, one step at a time, toward the current objective, and verify coordinates after each step.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

You are triggered when the orchestrator has received 2 or more consecutive tool_calls results that are unparsed (reasoning contains 'ResponseAdapter object at' or similar repr text) or that show no change in coordinates or context. Do not call tool_calls again. Read the current game state with get_game_state. Then send press_buttons with a single, explicit direction toward the stated goal (e.g., one step in the direction of the next waypoint). After each press_buttons call, check the coordinates. If the position changed, report success and return. If the position did not change after 2 presses in the same direction, try a perpendicular direction. Never issue more than 3 identical no-op inputs. Keep reasoning short and state the coordinates before and after each step. If HP is below 25%, prefer moves that head toward the nearest Pokemon Center and avoid ledges or unverified tiles.
