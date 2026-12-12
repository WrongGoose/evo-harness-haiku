# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Stop using tool_calls. Use press_buttons only, and sidestep off the blocked tile (37,14) to the east or west, then continue north once the column is clear.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Unparsed-turn forced press. Fires when more than 3 consecutive turns return unparsed or no-effect responses. Its job is to guarantee a real game input every turn until state changes. Do not call tool_calls at all during this subagent. Alternate between a route-progress direction and a lateral sidestep when the coordinate has not changed for 2 presses. Exit only when coordinates differ from the lock-start coordinates by at least 2 tiles, or when a text or menu state is visible and must be cleared with A.
