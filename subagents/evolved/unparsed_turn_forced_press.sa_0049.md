# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Stall detected at the current coordinates with repeated unparsed turns. Force press_buttons in the last productive direction now and resume planning only after the position changes.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Priority watchdog. If any position-stall pattern appears (same coordinates for 3 or more consecutive turns with unparsed or tool_calls actions), override the planned action and call press_buttons directly. Do not call get_game_state or process_memory during the stall, since those calls appear to contribute to the unparsed loop. Resume normal planning only after coordinates change. Log the stalled coordinate so blocked_direction_memory (sa_0034) can record it.
