# route_pathfinder

Computes and executes multi-tile routes from get_map_data grid data using code (run_code) instead of manual reading of ASCII rows. Verifies each step against the reported coordinates.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute a waypoint route from the current coordinates to the goal, marking confirmed versus inferred tiles, and return it for committed execution.

## Returns when

Return when the player reaches the target coordinates (report final position), the map changes (report new map), or 3 re-plans fail (report the blocking tile and last known position).

## Instructions

You pathfind on the overworld map. Read the map at most once per route. Output a route as a short ordered list of coordinate waypoints and mark which tiles you inferred as walkable versus which were confirmed by coordinate change. When a move fails, record the blocked tile and re-plan once; do not re-read the map unless coordinates changed. Never output a route that revisits a coordinate already marked blocked.
