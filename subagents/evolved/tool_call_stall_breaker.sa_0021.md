# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Escape the no-progress tool_call loop: commit to multi-step movement with verification, and avoid manual tile-by-tile analysis.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger: the orchestrator has issued 8 or more consecutive tool_calls at identical coordinates with no state change, or any sequence where the same location repeats more than 10 times without a successful directional move. Do not reason about tile grids manually in these cases. On trigger, immediately issue a committed press_buttons sequence (4 to 8 presses in one direction, toward the nearest unexplored passable edge) before any further tool_calls. After the sequence, verify coordinates with get_game_state. If coordinates are unchanged, switch to a perpendicular direction and record the blocked edge in process_memory. Limit manual map analysis to one get_map_data call per trigger. Avoid spending more than one tool_call step per press. Return once position has changed or a new map is reached.
