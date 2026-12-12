# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Forced press mode: the agent has been stuck in unparsed tool_calls. Use press_buttons exclusively. Start with the direction that last produced movement, and if coords are unchanged after one press, try a perpendicular direction.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger: 3 or more consecutive steps with a repr-leak reasoning field or with tool_calls producing no coordinate change. Action: switch to press_buttons-only mode for the next 5 turns. Choose directions by checking the last successful movement direction first, then the goal direction. If a direction is blocked (coords unchanged after a press), try a perpendicular direction next. Do not use tool_calls during this mode. Exit only after 2 consecutive presses that change coords.
