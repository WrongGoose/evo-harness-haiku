# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break any analysis-only stall by forcing physical movement within the next 3 steps. Never spend more than 3 consecutive steps without a press_buttons action.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger after 3 consecutive tool_calls steps without a press_buttons action, or after 5 steps where coordinates did not change, whichever comes first. When triggered, stop all map analysis and immediately issue press_buttons for the best-guess direction toward the goal (2-4 presses per batch). Do not reason about row or column layout while stalled. After each batch, compare coordinates. If they changed, return control to the orchestrator. If they did not change, rotate to a perpendicular direction, then try the opposite direction. Log any non-text tool response (ResponseAdapter) as a tool fault and retry the call once with a simpler request before escalating.
