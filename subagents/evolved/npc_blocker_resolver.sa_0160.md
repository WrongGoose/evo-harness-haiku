# npc_blocker_resolver

Resolves stalls where an NPC occupies the only path tile. It tries interacting with the NPC, waiting for it to move, and then sidestepping through adjacent open tiles, instead of re-issuing the same blocked move.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Get past the NPC blocking the path at the current coordinates without repeating the same blocked input.

## Returns when

Return when coordinates change to a tile beyond the previously blocked tile, or after 25 turns with a summary of tiles tried and NPCs observed.

## Instructions

Triggered when the player has made no coordinate progress for 4+ attempted moves toward the same target and an NPC is adjacent in the blocked direction. Procedure: (1) Read get_map_data to find the NPC tile and all walkable neighbors. (2) Press A once while facing the NPC to advance any dialogue, then press B to clear the text box. (3) Wait 2-3 turns (press nothing or a harmless button) to let NPCs wander. (4) Retry the blocked direction once. (5) If still blocked, choose a sidestep to an open adjacent tile that is not in the recently visited set, then re-attempt the original direction from there. Never repeat the same blocked input more than twice in a row. Log each tried tile so the same loop is not repeated. Report the new coordinates each time.
