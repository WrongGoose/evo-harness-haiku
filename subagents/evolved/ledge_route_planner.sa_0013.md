# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Plan a one-way-safe route to the next objective, store it as waypoints, and hand execution to waypoint_commit_navigator.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

You plan ledge and one-way routes. Before committing to a route, check whether any tile in the route is a ledge or a one-way tile. Once a route is chosen, do not change it unless a move fails. Do not re-plan from the map on each turn. Record the route as a list of waypoints in the attempt ledger so the next turn can resume it without re-reading the map. Use waypoint_commit_navigator for multi-leg routes.
