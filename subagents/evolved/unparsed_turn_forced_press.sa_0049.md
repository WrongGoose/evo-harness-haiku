# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Issue concrete press_buttons batches immediately when reasoning is unparsed and coordinates are stalled; rotate direction if no change.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Unparsed-turn forced press. When the previous response was unparsed and position is unchanged across 3+ steps, do not reason further. Immediately issue a press_buttons call with a concrete direction sequence (for example 4 presses in the currently intended direction). If the state shows no change after this batch, rotate to the next direction in the order: intended, perpendicular, reverse. Report coordinates after each batch. Do not wait for a parsed response before acting.
