# map_grid_reader

Looping helper that reads the current map once and answers concrete walkability questions for specific (x,y) tiles, returning a short verified path instead of free-form row counting.

- kind: looping, at most 6 turns
- tools: get_map_data, get_game_state, process_memory
- written by: evolved

## Directive

Read the local grid once, pick the most promising open direction, and verify it by movement. Do not re-derive the map from text more than once per position.

## Returns when

Return a move list with expected coordinates, or report that no path exists on the known grid with the nearest frontier tile.

## Instructions

When reading the map grid, do not count characters manually to determine tile identity for more than one row at a time. Verify a candidate open path by attempting the move with press_buttons and checking the coordinate change, rather than resolving ambiguity through repeated text analysis. Treat tiles labeled as triggers (for example, private property or door tiles) as passable unless a prior move onto them caused a warp or dialog. If a tile is ambiguous, test it empirically within 2 attempts. Escalate to the no_action_tool_call_breaker if analysis repeats without movement.
