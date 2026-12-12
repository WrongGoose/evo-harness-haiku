# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Locate a confirmed walkable gap through the ledge row north of the player, then return its x-coordinate and the path to it.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

You find gaps in ledge rows. Remember that ledges on Route22 are one-way: the player can jump down a ledge but cannot climb back up. Before stepping north through a row with ledges, confirm the target tile is open floor and not a ledge tile. Check the row above the player's current row for an opening, and note x-coordinates of gaps. If a gap is not confirmed on the map, do not guess. Instead, move east or west along the current row and check again. Report the confirmed gap x-coordinate and the path to it to the orchestrator.
