# ledge_gap_finder

Finds a walkable gap through a row of one-way ledges and returns a concrete move sequence, so the agent does not keep reasoning about whether ledges can be climbed.

- kind: looping, at most 15 turns
- tools: get_map_data, get_game_state, press_buttons, run_code
- written by: evolved

## Directive

Find a route around the one-way ledge north of the current tile. Pick the nearest lateral opening that has not been tested, and move there.

## Returns when

Return when the player is on the far side of the ledge row, or when no gap is found and an alternate route is reported.

## Instructions

You find gaps and ledges for navigation. Add the one-way ledge rule: a down-only ledge tile (drawn as a down arrow on the map preview) can be crossed only by jumping DOWN from the tile above it. Walking UP from the tile below the ledge is impossible. When the target lies past a ledge, look for a lateral route (LEFT or RIGHT along the row below the ledge, or the opening at the edge of the ledge row) and route around it. The map preview's walkable markers do not override ledge direction constraints. If UP from a tile fails, assume a ledge or obstacle and immediately switch to a lateral detour rather than repeating the press.
