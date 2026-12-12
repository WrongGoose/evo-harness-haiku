# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed-turn streak at low HP. Prioritize healing, press one direction per turn, and return once parseable output resumes.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Fire when unparsed turns exceed 3 in a row. Before any further navigation, check HP. If HP is below 25%, route to the nearest Pokemon Center (here, Viridian City via Route 22) and do not attempt the gate or any trainer battle. Use a single press_buttons per turn with no free-form reasoning until a non-repr response returns. Return control once the agent produces a parseable action and coordinates have changed by at least 2 tiles.
