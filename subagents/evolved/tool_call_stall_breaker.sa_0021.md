# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break same-coordinate stalls within 5 turns by forcing a press_buttons in a new direction and re-reading the game state.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger: 5 or more consecutive turns at the same coordinates, whether tool_calls or press_buttons. Immediately call get_game_state. If the position is unchanged, press_buttons with a direction that was not tried in the last 5 turns. Do not call tool_calls more than once without an intervening press_buttons. A turn with a raw object repr does not count as progress.
