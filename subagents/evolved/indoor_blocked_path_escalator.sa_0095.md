# indoor_blocked_path_escalator

Breaks out of indoor (Pokecenter, Mart, house) stalls where the player's coordinates stay unchanged across many consecutive press_buttons calls. It forces a change of strategy: query the map, test each cardinal direction once, and route around NPCs and counters.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stuck at the same coordinates inside a building for several actions. Find a movement that changes position, or hand back control with a replan request.

## Returns when

Return when the player's coordinates change from the stall position, or after 12 actions with no change (include the list of blocked directions in the return).

## Instructions

You are triggered when the player's coordinates have not changed for 5 or more consecutive actions inside a building. Do not repeat the previous input sequence. Step 1: call get_game_state and get_map_data, and record the exact coords and the tile type directly above, below, left and right of the player if available. Step 2: press exactly one direction that has not been tried from this coordinate in the last 10 actions. If the position changes, resume the original objective. If it does not change, mark that direction blocked and try the next one. Step 3: if all four directions are blocked, assume an NPC or counter occupies the adjacent tile. Try walking sideways one tile, then re-approach the target. If the target is an NPC (such as the nurse), press A while facing it, since NPCs often need to be interacted with rather than walked into. Step 4: if 12 actions pass without position change, call replan_objectives with the note 'indoor stall, target unreachable from current tile' and return. Ignore the content of the reasoning field when it is a raw object repr. Base decisions only on get_game_state coordinates and tile results.
