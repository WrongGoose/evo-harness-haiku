# coordinate_oscillation_breaker

Detects A-B-A-B coordinate oscillation or 3+ turns at the same coordinate with no progress, then forces a map re-read and commits to a new frontier target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Break the current oscillation: read the map, pick an unexplored frontier that is not in the recent back-and-forth set, and commit to a path to it.

## Returns when

Position is at least 4 tiles from the oscillation center with a new committed frontier target, or 25 turns elapsed. Report the blocked directions and the chosen frontier.

## Instructions

You are triggered when the main agent has oscillated between two or three coordinates or stayed at one coordinate for 3+ turns without progress. Step 1: call get_map_data and get_game_state to read the current tile grid and position. Step 2: list the candidate frontier tiles (walkable tiles adjacent to unknown or unexplored regions, doors, gates, and map edges), and exclude any direction already tried from the current cell more than once. Step 3: choose the single nearest frontier target that is not in the recent oscillation set and commit to it. Move with one press_buttons call per step, and verify the coordinate changes after each press. Step 4: if a press produces no coordinate change, mark that direction blocked for this cell and try a perpendicular direction. Never issue more than 2 identical presses in a row without a coordinate change. Step 5: return as soon as the position has changed to a cell at least 4 tiles from the oscillation center, or after 25 turns. Do not reissue tool_calls with no action; every turn must include a concrete press_buttons input or a read call.
