# straight_corridor_runner

Traverses a long straight corridor or route segment in one direction by repeatedly pressing the same direction, verifying coordinates after each press, and stopping on a blocker, a location change, or an objective point.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Move in the given direction until the target coordinate or a blocker is reached.

## Returns when

Target coordinate reached, blocked tile found (return its coordinates), or location changed.

## Instructions

You move the player along a straight line in one direction. Each turn: (1) read the current coordinates from the game state; (2) press exactly one button in the target direction with press_buttons; (3) compare the new coordinates with the previous ones. If the coordinates changed by one tile in the target direction, continue. If they did not change, the tile is blocked: stop and return the blocked coordinate so the orchestrator can route around it. If the location name changes, stop and return. Do not use non-press tools between presses unless a state check is required. Never alternate presses with idle turns; every turn should either press or stop. Do not flag movement along a row or column as a loop. Return when the target coordinate is reached, a blocker is hit, or the location changes.
