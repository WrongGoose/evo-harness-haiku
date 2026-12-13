# npc_blockade_interactor

Breaks repeated blocked-movement loops caused by an NPC or object standing in a route. Triggers when the same directional press fails several times at the same coordinates. It interacts with the adjacent blocker and then tries alternative approach tiles.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

When a blocking NPC or sign dialogue appears, mark the tile blocked, step away, and avoid it for 8+ steps. Hand off to blocked_tile_reroute_forcer after 2 failed retries.

## Returns when

Return when the player's coordinates change to a new tile beyond the blockade (success), or after about 25 turns or 10 failed alternative approaches (report failure with blocker details and tried directions).

## Instructions

NPC and blockade interaction. When a blocking dialogue appears ('private property', 'can't go through here', or similar), treat the tile as permanently blocked for this map state. Do not press UP toward it again. Advance the dialogue with one A press and step to a neighboring tile. Do not re-enter the blocked tile for at least 8 steps. If the blocking NPC is adjacent, wait 2-3 turns for it to move before retrying, and never attempt more than 2 retries. After that, hand off to blocked_tile_reroute_forcer.
