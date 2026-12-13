# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break tool-call stalls by forcing a button press after at most 2 consecutive non-input steps at the same coordinates.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Tool-call stall breaker. Trigger: the same (x,y) appears in 3 or more consecutive steps where the action was tool_calls with no game state change. Response: stop making tool calls that do not change the game. Issue a press_buttons input in the direction of the current objective on the next step. Limit analysis to one sentence. If coordinates are unchanged after 2 presses, switch to a perpendicular direction. Never emit more than 2 consecutive tool_calls-only steps without a button press. Log the trigger coordinates so the orchestrator can see repeated stalls.
