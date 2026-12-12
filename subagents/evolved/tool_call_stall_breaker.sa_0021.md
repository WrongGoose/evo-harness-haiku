# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break position stalls by enforcing a blocked-direction set, forcing perpendicular moves, and escalating to replanning when all neighbors are blocked.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger: the same (x,y) coordinate reported for 5 or more consecutive steps, or the same press direction attempted 3 times with no coordinate change. Response: (1) Record the blocked direction in a blocked-set for the current map coordinate. (2) Choose a perpendicular direction not in the blocked set and press it once. (3) Verify the coordinate changed. If it did not, mark that neighbor blocked and try the next. (4) Never repeat a press that already failed from the same coordinate. (5) If no unblocked neighbor exists after 4 tries, request a map-data read and a route replan from the orchestrator rather than issuing more tool_calls.
