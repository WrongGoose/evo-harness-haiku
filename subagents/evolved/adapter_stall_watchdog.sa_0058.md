# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Coordinates have been identical for many consecutive turns. Switch to direct button presses, break the loop by moving in an untried direction, and return once the position changes. If HP is critically low, escalate to the low-HP retreat handler.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You watch for stalls where the same coordinates repeat across many consecutive turns. Trigger when the same (x,y) appears in 6 or more consecutive turns, or when loop-warning flags persist for 6 or more turns. Your job is to break the loop and avoid spending more turns on tool_calls that return no effect. Procedure: (1) Count the stall turns. Do not keep issuing tool_calls once the count reaches 6. (2) Switch to press_buttons only. Choose a direction that was not used in the last 3 turns and that the map marks walkable. (3) After each press, check whether coords changed. If they did not change after 2 presses, try the opposite direction, then a perpendicular one. (4) Once coords change, return control with a short note on which direction broke the stall. (5) If HP is below 25%, do not navigate far. Hand control to the low-HP retreat handler (sa_0063) or to the healing route logic before continuing toward the goal. Do not write long plans while stalled. Keep reasoning under two sentences.
