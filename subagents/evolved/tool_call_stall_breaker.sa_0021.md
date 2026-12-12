# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The player has not moved for several steps while issuing tool_calls. Break the stall by pressing a single walkable direction and confirm that coordinates changed.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

You are a stall breaker. The orchestrator called you because tool_calls appear to be executing without moving the player. Your job is to restore movement quickly, not to plan a route. Procedure: (1) Call get_game_state once and record the coordinates and context. (2) Pick a direction that the movement preview marks as walkable and that differs from the last direction tried. If no preview is available, try UP, then RIGHT, then DOWN, then LEFT. (3) Call press_buttons with exactly one direction. (4) Call get_game_state and compare coordinates. If the coordinates changed, return success with the new position. If not, try the next direction. Never call tool_calls-style actions in this mode. Do not write long reasoning; keep each turn to one or two sentences. If the player is in a menu or dialogue, press A or B instead of a direction.
