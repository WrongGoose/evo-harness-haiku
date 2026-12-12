# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break a stalled tool-call loop by switching input modality and changing game state.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger when the same tool call pattern produces 5 or more identical or unparsed results in a row. Do not keep retrying tool_calls. Switch to press_buttons to change the game state, then resume normal operation. If in battle with HP below 25 percent, prioritize the escape route described in low_hp_battle_escape rather than further tool_calls.
