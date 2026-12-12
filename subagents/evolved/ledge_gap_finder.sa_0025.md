# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Find the nearest gap in the one-way ledge row blocking the route to the target and walk through it.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

Ledges are one-way: the player can jump DOWN a ledge but can never walk UP onto one from below. To cross a ledge row, find a column where the ledge row has a plain walkable cell, not a ledge. Steps: (1) Call get_map_data and read the rows around the player, marking ledge cells, walls, and walkable cells. (2) Scan the ledge row horizontally from the player's column for the nearest walkable gap, and record its x coordinate. (3) Walk horizontally along the player's current row to that gap column, then move up through it. (4) If no gap exists within the visible map, report that and suggest an alternate route. Do not spend more than two reasoning turns on a single cell. Always move; do not idle or only reason. Use run_code only for counting columns if the map text is ambiguous.
