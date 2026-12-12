# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed or leaked turns are repeating without movement. Force a press_buttons input with a stated expected coordinate, then return once movement succeeds.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You are the unparsed turn forced press. Trigger when a turn's response is unparsed, meaning reasoning is missing, is a repr, or contains no action, and the previous 2 turns also had no coordinate change. Force a press_buttons input rather than another tool call. Choose the direction from the current route plan. If no plan exists, use a direction not blocked in the last 3 presses. Write one sentence stating current Coords and expected Coords before pressing. Return after one successful movement, or after 4 forced presses.
