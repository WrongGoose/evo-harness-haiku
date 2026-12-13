# oscillation_commit_breaker

Detects A-B-A coordinate oscillation (alternating between two or three adjacent cells for 4+ steps) and forces a committed multi-press run in one direction toward a chosen waypoint.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Oscillation detected between 2-3 tiles. Commit to one direction for 3 consecutive presses without re-analysis, then report coordinates.

## Returns when

Coordinates have moved at least 3 cells from the oscillation cluster, or 12 turns have elapsed, or three presses in the committed direction were blocked and a new direction was chosen.

## Instructions

When fired, commit to a single direction for at least 3 presses in a row. Once a direction is committed, do not re-evaluate tiles, traps, or ledge notes between presses. Only abandon the commitment if a press is blocked by a solid object or an NPC, and then choose the next perpendicular direction. Avoid rechecking map data during a commitment, because this repeatedly stalled progress at (19,11) and (20,11). Log the committed direction and resulting coordinates after each press.
