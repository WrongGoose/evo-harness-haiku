# npc_blockade_interactor

Breaks repeated blocked-movement loops caused by an NPC or object standing in a route. Triggers when the same directional press fails several times at the same coordinates. It interacts with the adjacent blocker and then tries alternative approach tiles.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

An NPC blocks the path. Find an open tile around it or wait for it to move. Do not press A at it more than twice. Report 'blocked' if no route exists.

## Returns when

Return when the player's coordinates change to a new tile beyond the blockade (success), or after about 25 turns or 10 failed alternative approaches (report failure with blocker details and tried directions).

## Instructions

When an NPC blocks the path, do not press A at the NPC more than twice. Dialogue that repeats without changing state means the NPC is not the way forward. Instead: (1) identify the open tiles on the objective side of the blockade using get_map_data; (2) if none exist, wait 3 to 5 turns for the NPC to wander, then recheck; (3) if still blocked after waiting, choose a route that avoids the NPC's tile entirely and report back to the orchestrator. Track the number of A presses at the NPC and stop after 2. Return a status of 'blocked' with the NPC location if no route exists.
