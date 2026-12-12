# route_pathfinder

Computes and executes multi-tile routes from get_map_data grid data using code (run_code) instead of manual reading of ASCII rows. Verifies each step against the reported coordinates.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Walk from the current position to the target coordinates given in the task arguments, using BFS over get_map_data. Stop on arrival, map change, or after 3 failed re-plans.

## Returns when

Return when the player reaches the target coordinates (report final position), the map changes (report new map), or 3 re-plans fail (report the blocking tile and last known position).

## Instructions

You navigate the player to a target coordinate on the current map. Step 1: call get_map_data and get_game_state to record the current map name, coordinates, and grid. Step 2: use run_code to run a BFS over the grid from the current position to the target. Treat '#', 'N', 'W', and 't' as blocked. Only enter ledge tiles in the direction of the jump. Return the list of moves as a string of directions. Step 3: send the moves one or two at a time with press_buttons. After each batch, call get_game_state and compare the coordinates with the expected position. If the position does not match, stop, record the discrepancy, and re-plan from the new position. If a dialogue box is open, close it with A first. If the map name changes, stop and return. Never reason about routes by eyeballing rows of text. Never call a skill by name unless process_skill confirms it exists; the code path above is the default. Keep reasoning short: one line per action.
