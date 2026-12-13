# coord_freeze_breaker

Detects when the player's coordinates have not changed for many consecutive steps, regardless of whether the reasoning text is readable, and forces a concrete movement change to escape.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Detect no-progress coordinate freezes, including tool_call-only freezes, and force a physical movement input within 2 steps.

## Returns when

Return success when coords change from the frozen position. Return failure with a diagnostic summary (coords, location, context, directions tried) after one full direction cycle with no movement.

## Instructions

Trigger on any stall signal, including pure tool_call streaks as well as press_buttons no-ops. Count consecutive steps where Coords are identical to the prior step's Coords; if the count reaches 3 and the actions in that span were tool_calls, hand off to stalled_tool_call_breaker or perform the same break directly: issue one press_buttons direction input, then verify Coords changed. Do not spend more than 2 consecutive steps issuing tool_calls without a physical input. Prefer directions not previously blocked at this coordinate. If a direction was pressed and Coords did not change, mark that direction blocked at that coordinate and try a different one. Always write reasoning as plain text.
