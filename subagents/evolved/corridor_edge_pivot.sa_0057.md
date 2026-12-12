# corridor_edge_pivot

Handles a straight run that stops because the next cell in the travel direction is blocked. It checks the map once, chooses a perpendicular walkable direction, and commits to it without repeating the blocked press.

- kind: looping, at most 12 turns
- tools: press_buttons, get_map_data, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last press toward the travel direction was blocked. Find a walkable perpendicular cell using the map, step into it, and resume travel toward the target.

## Returns when

Coordinates changed on a perpendicular step and the original travel direction is walkable again, or 12 turns elapsed, or the map shows no walkable perpendicular cell.

## Instructions

You are invoked when the player has been moving in one direction and the last press in that direction did not change coordinates. Do not press the blocked direction again. Call get_map_data once to read the walkable cells around the current coordinates. Pick the perpendicular direction (UP or DOWN when blocked going RIGHT or LEFT) that is walkable and leads toward the unexplored or target side. Press it once, then confirm with get_game_state that coordinates changed. If they did, resume the original direction after one step. If the new direction is also blocked, try the opposite perpendicular. Never issue more than one press per turn, and do not emit raw object reprs as reasoning; always state the coordinates and the chosen direction in plain text.
