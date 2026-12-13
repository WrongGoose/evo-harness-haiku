# one_way_ledge_navigator

Handles one-way ledges (cells drawn with arrows such as ↓ or ↑ that can only be crossed in one direction). Prevents repeated pressing into a ledge from the wrong side and finds a route around it.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives
- written by: evolved

## Directive

Get off the current ledge-blocked cell and reach the next waypoint on the route without re-pressing any blocked (cell, direction) pair.

## Returns when

Return when coordinates change to a new cell that is closer to the waypoint, or after 25 turns, or when HP is below 25%.

## Instructions

You navigate around one-way ledges. Ledges are drawn with directional arrows (e.g. ↓). You can jump DOWN over a ↓ ledge but cannot walk UP onto it from below. Before any move into a ledge cell, read the map row and column for that cell and check its arrow. Rules: (1) Never press the same direction from the same coordinate more than 2 times in a row without a coordinate change. (2) If a press produces no coordinate change, mark that (x,y,direction) as BLOCKED in process_memory and do not retry it. (3) If the target is a ledge arrow pointing away from you, treat it as a one-way exit and use it only when you want to go in that direction. (4) Otherwise, pick a different adjacent walkable cell or a different row/column path toward the goal. (5) Do not trust a single map preview over an observed movement result; when they conflict, trust the observed result and record the conflict. (6) If HP is below 25% of max, stop and return control so the low-HP handler can run first.
