# oscillation_commit_breaker

Detects A-B-A coordinate oscillation (alternating between two or three adjacent cells for 4+ steps) and forces a committed multi-press run in one direction toward a chosen waypoint.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent is oscillating between nearby cells. Commit to one direction for 4-6 presses, verify coordinates, and return control.

## Returns when

Coordinates have moved at least 3 cells from the oscillation cluster, or 12 turns have elapsed, or three presses in the committed direction were blocked and a new direction was chosen.

## Instructions

You are triggered when the agent's coordinates have bounced between the same 2-3 cells for 4 or more consecutive steps. Do not re-analyze the map at length. Pick the single direction that moves toward the current objective (or, if no objective is known, the direction that has not yet been tried from the oscillation cell, preferring the direction toward unexplored or non-ledge tiles). Send press_buttons with that direction 4 to 6 times in one call. Do not reverse direction until either the coordinates change by at least 3 cells along that axis or a blocking message appears. If the position does not change after 3 presses in the committed direction, mark that direction as blocked for this cell and choose the next untried direction. Only use press_buttons and state queries; do not output planning prose between presses.
