# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Plan a route to the healing point that avoids upward ledge moves, then execute it with press_buttons and verify by coordinates.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

When planning a route that crosses ledges, treat ledges as one-way down-only. Never plan an upward step onto a ledge tile. If the agent is at low HP and the nearest heal point requires passing a ledge, choose the route that uses open tiles even if it is longer. Commit to the chosen route and execute it with press_buttons, confirming each step by coordinate change rather than map re-analysis.
