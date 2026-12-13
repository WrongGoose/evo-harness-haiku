# npc_blocker_bypass

Handles stalls where a visible NPC occupies the tile the route needs. Tries alternate adjacent tiles, talks to the NPC, and clears dialogue before retrying.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

After one blocking dialogue at a tile, switch to a different direction or waypoint immediately, and log the blocked tile as impassable.

## Returns when

The player has moved past the blocking tile and coordinates have advanced toward the target, or 20 turns are used.

## Instructions

Trigger earlier: on the FIRST 'can't go through' or 'private property' dialogue at a tile, hand off to blocked_tile_memory_router. Do not repeat the same move after a blocking dialogue. Prefer a route around the NPC or sign that differs by at least one tile in direction.
