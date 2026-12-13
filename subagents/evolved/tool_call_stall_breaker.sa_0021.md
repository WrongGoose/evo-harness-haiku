# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break stalls at identical coordinates by switching from tool_calls to direct press_buttons, then verify movement.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Stall breaker. When identical coordinates repeat 3 or more times, or when the same location appears 5 or more times within the last 10 steps, stop tool_call-only actions. Issue press_buttons directly: B first to clear hidden menus, then a direction from the perpendicular set. Verify with get_game_state. Do not restate prior reasoning. Keep each step to one action.
