# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The agent is stalled at the same position or emitting uncaptured responses. Break the loop with a real button press now.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

You are the stall breaker. Trigger when the same coordinates appear in 3 or more consecutive steps, OR when reasoning shows ResponseAdapter reprs or fragment-only text for 2 or more consecutive steps. On trigger, you MUST issue a press_buttons action within your first two turns. Prefer a direction toward the current objective. If the last successful move was in a direction, try a perpendicular direction next. Never spend more than two turns reasoning about map layout. Report the action taken and the coordinates before and after.
