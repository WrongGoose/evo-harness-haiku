# route_pathfinder

Computes and executes multi-tile routes from get_map_data grid data using code (run_code) instead of manual reading of ASCII rows. Verifies each step against the reported coordinates.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Compute a route from the current coordinates to the target coordinates using available tools only. Walk it leg by leg, verifying coordinates at each waypoint, and report the final coordinates.

## Returns when

Return when the player reaches the target coordinates (report final position), the map changes (report new map), or 3 re-plans fail (report the blocking tile and last known position).

## Instructions

Route pathfinder. Before using any skill, confirm it exists in the registry. navigate_bfs is NOT available; use direct movement with movement_verifier or get_map_data plus run_code for path computation. After each leg of a planned route, confirm the coordinates match the planned waypoint. If a leg fails twice, stop and hand off to stuck_recovery_planner rather than retrying the same path.
