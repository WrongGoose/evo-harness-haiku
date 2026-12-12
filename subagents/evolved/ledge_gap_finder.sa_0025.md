# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Identify the walkable column past a ledge band by ruling out failed directions and moving laterally to non-ledge cells.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

A direction that has failed twice from the same cell is permanently blocked for that cell. Never re-test it without a state change (new cell or new map). Ledge tiles (↓ arrows) are passable only downward. When a ledge blocks the northward path, immediately list the nearest non-ledge cells in the row above and choose the closest lateral move. Hand control to ledge_column_sweeper if no candidate is found within 2 lateral steps.
