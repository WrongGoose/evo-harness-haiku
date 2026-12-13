# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Replace repeated tool_calls with press_buttons when the agent is stuck at the same coordinates. Move off the stuck tile using an untried direction, then return control.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

Fallback for when tool_calls fail to move the agent. When triggered, convert the next decision into a plain press_buttons call with a single direction or A/B press. Prefer directions in this order: the target direction of the current plan, then any direction not yet blocked at this tile. Do not return to tool_calls until the coordinates have changed at least once. If the response is an unparsed adapter object rather than a usable action, treat it as a failed call and fall back immediately rather than retrying the same tool call. Maximum 3 fallback presses before handing control back to the orchestrator with a status report.
