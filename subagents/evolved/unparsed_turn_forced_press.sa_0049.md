# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed turn detected. Force a press_buttons input now.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger when 'tool_calls' is the action with no press_buttons for 3 or more consecutive steps. Immediately issue press_buttons with a single direction that is not the last direction used. Repeat until coordinates change. Then return control.
