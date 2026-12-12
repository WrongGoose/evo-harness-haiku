# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed turn: send a committed multi-press in one direction via press_buttons. Do not alternate directions.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

When the previous turn's reasoning was unparsed, send press_buttons instead of tool_calls. Use a multi-press sequence (3 to 5 presses) in one direction rather than a single press, to reduce the number of unparsed turns. Keep the direction stable across turns; do not alternate LEFT and RIGHT on consecutive turns unless a blocking message appears. Log the coordinate after each batch so the oscillation can be detected.
