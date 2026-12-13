# one_way_ledge_navigator

Handles one-way ledges (cells drawn with arrows such as ↓ or ↑ that can only be crossed in one direction). Prevents repeated pressing into a ledge from the wrong side and finds a route around it.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives
- written by: evolved

## Directive

The ledge at (37,13) has failed twice. Mark it blocked and find the alternate passable route.

## Returns when

Return when coordinates change to a new cell that is closer to the waypoint, or after 25 turns, or when HP is below 25%.

## Instructions

When a ledge cell has been bumped twice without moving the player, mark that direction as blocked for this map and stop attempting it. Search for an alternate passable neighbor (the cell below the ledge, a side corridor, or the reverse path) and move onto it. Do not re-enter the ledge from the same side more than twice in total. Log each blocked edge so later attempts can skip it.
