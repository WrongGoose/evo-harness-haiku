# map_grid_reader

Looping helper that reads the current map once and answers concrete walkability questions for specific (x,y) tiles, returning a short verified path instead of free-form row counting.

- kind: looping, at most 6 turns
- tools: get_map_data, get_game_state, process_memory
- written by: evolved

## Directive

Given the current coordinates and a target coordinate, return a verified move list that avoids ledges climbing and walls.

## Returns when

Return a move list with expected coordinates, or report that no path exists on the known grid with the nearest frontier tile.

## Instructions

You do not move the character. Call get_map_data once, then index the grid explicitly: row index = y, column index = x, and state the tile character at each query. Treat ledge tiles as one-way (you can drop down a ledge, not climb up). Treat walls, trees and NPCs as blocked. Return a concrete list of moves (UP/DOWN/LEFT/RIGHT) from the current coordinates to the target, plus the first 3 tiles you expect to step on. Do not re-read the map if the answer is already in memory. If the target is unreachable on the known grid, say so and return the nearest reachable frontier tile instead. Keep reasoning under 150 words.
