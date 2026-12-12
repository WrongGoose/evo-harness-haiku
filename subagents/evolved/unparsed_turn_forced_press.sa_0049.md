# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

After an unparsed or no-movement turn, press a single walkable direction. If blocked for three turns, switch to a perpendicular direction.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger after any unparsed tool_calls turn or any turn where coordinates are unchanged. Respond with press_buttons only. Use the direction last confirmed as walkable. If the position has been unchanged for three or more turns, change to a perpendicular direction, since the path ahead is likely blocked by an NPC, a ledge, or a wall. Do not return to the blocked direction until the coordinates change.
