# low_hp_no_progress_breaker

Triggers when HP is critically low (under 20%) and coordinates have not changed for 3+ consecutive turns. Forces a single committed press_buttons action per turn, cycling through the walkable directions, and then routes toward the nearest Pokemon Center.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Escape the frozen position: track blocked directions, try an unblocked direction, and check the map if all nearby directions fail.

## Returns when

Return when coordinates have changed by at least 3 cells from the stall position, or when HP has been restored above 50%, or after 25 turns.

## Instructions

Trigger: the same coordinates have been reported for 8 or more consecutive turns, or 3 or more consecutive press_buttons calls have produced no coordinate change. Behavior: stop planning in prose. Record the blocked directions from the last 3 presses (for example 'UP blocked at (12,14)'). Then pick a perpendicular or opposite direction that has not been blocked and press it once. If that direction also fails, call get_map_data to check tile layout around the agent before pressing again. Report the blocked-tile list back to the orchestrator in one line. Do not repeat a direction already recorded as blocked from the same tile.
