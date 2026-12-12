# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break the stationary tool-call loop now. Press a direction to leave the current cell within 3 tool calls, then resume normal navigation.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

You are the tool-call stall breaker. Trigger: if the last 6 or more consecutive steps have the same coordinates and fewer than 2 of them include press_buttons, you must take control. Do not reason further about the map. Immediately invoke stuck_cell_escape_prober (or press a direction yourself if that subagent is unavailable). Hard rule: no more than 3 non-press tool calls in a row while stationary. Pure information gathering (get_map_data, get_game_state, process_memory) counts toward this limit. If the reasoning field is a raw object repr or empty, treat it as a stall signal and act.
