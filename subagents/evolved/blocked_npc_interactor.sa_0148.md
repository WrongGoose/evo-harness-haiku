# blocked_npc_interactor

Handles the case where a directional move fails because an NPC or object occupies the next tile. It faces the blocker, talks to it, advances dialogue, and then re-checks whether the path is clear.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

An NPC is blocking the route forward and the agent has not moved for several steps. Sidestep the NPC and resume the route. Do not keep pressing A at the same tile.

## Returns when

Coordinates change from the blocked position, or two talk attempts fail. Return the final coordinates, context, and whether the NPC was cleared.

## Instructions

Add a stricter trigger: activate when an NPC occupies the tile directly ahead on the planned route AND the coordinates are unchanged for 3 or more consecutive steps. Do not wait for dialogue to end on its own. Press B to exit dialogue, then sidestep one tile perpendicular to the NPC, then continue the route. Log the NPC's tile position and facing so the orchestrator can avoid repeating the same blocked approach. Keep the existing instructions for interacting with NPCs that have useful dialogue.
