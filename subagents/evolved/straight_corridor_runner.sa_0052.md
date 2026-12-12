# straight_corridor_runner

Traverses a long straight corridor or route segment in one direction by repeatedly pressing the same direction, verifying coordinates after each press, and stopping on a blocker, a location change, or an objective point.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

On a straight corridor, batch directional presses toward the target. Stop when the coordinates stop changing or a battle or dialogue begins.

## Returns when

Target coordinate reached, blocked tile found (return its coordinates), or location changed.

## Instructions

On a straight corridor with a known direction, send multi-step directional presses (e.g. several LEFT presses in one batch) instead of one tile per turn. Stop the batch when coordinates stop changing, a battle or dialogue starts, or the corridor bends. Use this for long westward or eastward runs such as Route22, where single-tile turns waste the step budget.
