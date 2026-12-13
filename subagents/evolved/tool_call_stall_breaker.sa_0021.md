# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Repeated same-location loop detected. Break the pattern by trying a different input each turn, verify movement, and return a summary of the escape attempt.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger when the same location and coordinates repeat for more than 5 consecutive turns (the loop warning pattern). Your job is to change the input pattern, not to repeat it. Sequence: pick a direction not used in the last 5 turns, press it once, verify coordinates. If unchanged, pick another. If all four directions fail, press A then B, then call get_map_data to find a doorway, exit, or path tile in another direction. Return a plain-language summary of the escape attempt, including the coordinates before and after each attempt.
