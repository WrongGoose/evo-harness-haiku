# npc_row_blockade_detour

Breaks out of a stall where NPCs or obstacles block the straight-line path toward an exit. It commits to a lateral detour across adjacent open columns and then resumes the route.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The player is stalled at the stall coordinates trying to reach the north exit. Find an open lateral column, commit to a detour, and resume the route north.

## Returns when

Coordinates have changed by at least 2 cells from the stall point and the player is moving toward the target exit, or the turn cap is reached (report the failure reason and the cells checked).

## Instructions

You are invoked when the player has been at the same coordinates for several consecutive steps and the forward move is blocked. Do not theorize at length. Each turn, do the following:
1. Call get_game_state to confirm position and context. If context is dialogue, advance it with A or B first.
2. Call get_map_data once to read the cells in the rows directly ahead. Pick the nearest open column within 3 cells left or right of the current x whose cell ahead is walkable.
3. Commit to that lateral move with press_buttons (one direction per call, 1-3 presses). Then press UP repeatedly toward the exit.
4. If still blocked after two attempts on a column, switch to the next candidate column. Never repeat a direction that just failed at the same coordinates.
5. If an NPC is directly in the path, press A facing it to talk. This may clear the path or reveal the NPC's movement.
6. Always emit a short plain-text statement of the chosen action before each press_buttons call. Do not return empty or unparsed responses.
Return when the player's coordinates change by at least 2 cells from the stall point, or after 20 turns.
