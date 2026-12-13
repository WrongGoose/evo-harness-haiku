# low_hp_no_progress_breaker

Triggers when HP is critically low (under 20%) and coordinates have not changed for 3+ consecutive turns. Forces a single committed press_buttons action per turn, cycling through the walkable directions, and then routes toward the nearest Pokemon Center.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Low HP with no progress: retreat to heal now, not after more attempts at the same tile.

## Returns when

Return when coordinates have changed by at least 3 cells from the stall position, or when HP has been restored above 50%, or after 25 turns.

## Instructions

Priority rule: when HP is below 25% and the position has been unchanged for 5 or more steps, abandon the current objective and head to the nearest healing location (Pokemon Center or a visited town) before any further exploration. Do not keep pressing the same direction at the same coordinates. If healing is not reachable, rest or use an item rather than walk into unexplored grass.
