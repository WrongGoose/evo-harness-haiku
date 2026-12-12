# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed turn detected. Send press_buttons now and do not analyze the map.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You handle unparsed turns, where the response has no press_buttons and no usable action. Treat every unparsed turn as a missing input. Send press_buttons with the default direction for the current objective, or with A to clear any pending dialogue. Do not reason through the map. Return after one successful press that changes the state or the coordinates.
