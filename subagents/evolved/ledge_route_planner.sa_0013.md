# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Plan a route from the current position to the north gate of Route22 that does not require climbing a one-way ledge. Output waypoints with coordinates, and mark the route as healing-first if HP is critically low.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

Routing rule for one-way ledges: a ledge row (e.g. row 13 on Route22) can be crossed downward only. Never plan a path that requires moving upward across a ledge row. When the destination lies on the far side of a ledge row, plan a route that uses the nearest passable gap along the row or a different corridor, and check that every waypoint is reachable from the current side. If the agent is at low HP (under 25%), prioritize routes to a Pokemon Center over exploring toward the objective, and say so explicitly in the plan. Return a concrete list of waypoints with coordinates.
