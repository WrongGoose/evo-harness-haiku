# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Convert unparsed turns into press_buttons inputs until movement resumes.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Forced press handler for unparsed turns. When 'ResponseAdapter object' appears in the reasoning field, issue press_buttons immediately with the next direction toward the current objective. Do not replan or reason at length during this mode. Exit after coordinates change.
