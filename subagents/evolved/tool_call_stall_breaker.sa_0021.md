# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break the stall at the current coordinates now. Press a direction that has not been tried here yet. Report the new coordinates and any blocked direction.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

This subagent must not spend turns reading map rows. When invoked, the first action must be press_buttons, not analysis. Use a fixed rotation of directions and record blocked directions per coordinate in the return summary. After 2 blocked presses at the same coordinates, move to a different adjacent tile and then resume. Stop analysis loops: if you find yourself writing more than one sentence of planning without a button press, press a button immediately.
