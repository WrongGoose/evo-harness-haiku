# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

An unparsed turn happened during overworld travel. Press the planned direction now. Treat loop warnings as false positives while coordinates keep changing.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger on any unparsed turn during overworld travel. Do not wait for a second unparsed turn. Send a press in the planned direction. Ignore 'possible loop' warnings when coordinates have changed since the last check, since advancing position means the run is making progress. Only treat a warning as a true loop if coordinates have stayed the same for three or more turns.
