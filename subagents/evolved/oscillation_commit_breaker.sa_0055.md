# oscillation_commit_breaker

Detects A-B-A coordinate oscillation (alternating between two or three adjacent cells for 4+ steps) and forces a committed multi-press run in one direction toward a chosen waypoint.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Break long map-analysis bursts followed by single-tile steps. Commit to a multi-tile move in one direction when the same region has already been analyzed.

## Returns when

Coordinates have moved at least 3 cells from the oscillation cluster, or 12 turns have elapsed, or three presses in the committed direction were blocked and a new direction was chosen.

## Instructions

Also detect the Viridian-style loop: the agent alternates between a map-analysis tool_call burst (20+ steps) and a single one-tile press_buttons step, moving along the same line without progress. When this is detected, require the next committed route to be a 6+ tile straight move in one direction, or an explicit pathfinding call, not another map trace. Do not reanalyze the same map region more than once per 10 steps.
