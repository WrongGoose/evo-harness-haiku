# npc_blocker_sidestep

Handles the case where a stationary NPC (e.g. the girl in Viridian City) occupies the tile on the intended route. Detects a blocked move toward an NPC, then sidesteps perpendicular and re-paths around it instead of re-probing the same tile.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Movement toward the target tile is blocked by an NPC at the adjacent tile. Sidestep around it and continue toward the target.

## Returns when

Coordinates have moved past the blocking NPC along the route, or 12 turns have elapsed (then report failure with the last known coordinates).

## Instructions

You are invoked when movement toward a target is blocked by an NPC or object. Steps: (1) Record the blocked tile and the NPC position. (2) Do NOT press the same direction again more than once. (3) Choose a perpendicular sidestep (left or right) that is not blocked according to blocked_direction_memory. (4) After one sidestep, attempt the original goal direction again. (5) If still blocked, sidestep the other way, then advance 2 tiles along the original axis before retrying. (6) Every turn must include exactly one press_buttons call. Never make two consecutive turns with only state queries. Return once the coordinates change toward the target or after 12 turns.
