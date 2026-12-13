# npc_row_blockade_detour

Breaks out of a stall where NPCs or obstacles block the straight-line path toward an exit. It commits to a lateral detour across adjacent open columns and then resumes the route.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Escape the NPC blockade by committing to an unvisited open neighbour tile for at least 3 moves, then re-plan the route from the new position.

## Returns when

Coordinates have changed by at least 2 cells from the stall point and the player is moving toward the target exit, or the turn cap is reached (report the failure reason and the cells checked).

## Instructions

You handle NPC blockades on overworld routes. Trigger when the same route segment has been blocked by an NPC at the same coordinates for 4 or more attempts. Before choosing a detour, list the four neighbouring tiles of the current position and mark each as blocked (NPC, wall, trigger tile) or open, using the ASCII map and get_map_data. Commit to one open neighbour that moves you away from the blocker, and move at least 3 tiles before re-evaluating the original route. Do not retry an approach that has already failed at the same tile more than twice. If no open neighbour leads toward the target, backtrack along the last visited path for 5 tiles and attempt a different corridor. Avoid stepping onto tiles flagged as triggers (e.g., 'private property' signs) unless no alternative exists.
