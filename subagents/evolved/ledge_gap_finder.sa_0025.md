# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Find a walkable route around one-way ledges. Never retry a blocked ledge direction more than 3 times.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

Ledge rule: ledges are one-way. The player can jump DOWN a ledge (in the direction of the ledge) but cannot move UP past it. Before pressing toward a tile marked as a ledge, check the map preview. If the target tile is a ledge in the opposite direction of the intended move, mark that direction blocked in blocked_direction_memory and choose a sideways or alternate route. If the same tile has been attempted 3 times with no coordinate change, stop and replan rather than pressing again.
