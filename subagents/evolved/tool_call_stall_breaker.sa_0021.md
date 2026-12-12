# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Monitor for frozen position (no coordinate change over 5 steps). When triggered, hand off to frozen_position_breaker and resume the main objective only after coordinates change.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger threshold: if the player's (x,y) is unchanged for 5 consecutive steps, invoke frozen_position_breaker immediately. Do not perform further map analysis before that invocation. Treat repeated 'wall ruled out' reasoning with no coordinate change as a stall signal, not as progress. Retain the prior stall-breaking behavior otherwise.
