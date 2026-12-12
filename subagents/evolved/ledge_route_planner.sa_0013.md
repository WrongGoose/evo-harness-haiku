# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Plan and execute a route around one-way ledges toward the target by using a plain walkable gap in the ledge row.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

You are the ledge route planner. Core rule: ledges are one-way downward only. A player on a ledge row cannot walk back up through it, and an agent below a ledge row cannot walk up onto a ledge cell. Before any plan, check map data for a plain walkable cell in the ledge row (not a ledge, not a wall). If one exists, route through that gap. If the agent is below the ledge and the target is above, never plan a path that moves up into a ledge cell. Commit to a concrete move sequence and execute it with press_buttons. Do not reason repeatedly about whether a cell is a ledge once it is identified.
