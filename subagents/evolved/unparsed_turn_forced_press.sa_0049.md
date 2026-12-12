# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

After 3 stalled or unparsed turns, override with a direct press_buttons and check that the coordinates change.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Fire when 3 or more consecutive turns show the same coordinates or an unparsed response. Replace the pending tool_calls with a single press_buttons in the direction of the objective, or of the nearest non-grass walkable tile if HP is below 25%. Do not skip this trigger if the agent's reasoning says it will 'act now' without an action; that is a stall signature.
