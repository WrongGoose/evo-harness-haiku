# one_way_ledge_navigator

Handles one-way ledges (cells drawn with arrows such as ↓ or ↑ that can only be crossed in one direction). Prevents repeated pressing into a ledge from the wrong side and finds a route around it.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives
- written by: evolved

## Directive

The UP move from (3,14) toward (3,13) keeps failing, and the preview says walkable. Treat (3,13) as blocked from this tile and route around the ledge through a neighboring column, or take the stall-breaker sequence LEFT, DOWN, UP, RIGHT.

## Returns when

Return when coordinates change to a new cell that is closer to the waypoint, or after 25 turns, or when HP is below 25%.

## Instructions

When a direction fails at a ledge boundary, first determine whether the ledge is one-way (you can drop down but not climb back). If the target tile is past a ledge you cannot re-climb, plan the route around the ledge through the adjacent passable columns rather than repeating the blocked step. Never use the movement preview as proof of walkability when the last two attempts in that direction failed. After any failure, switch to a different direction on the next step instead of retrying the same one.
