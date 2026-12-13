# npc_block_resolver

Handles an NPC or sign blocking the only forward tile: interact, advance dialogue to completion, then step around or away from the blocker.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, run_code
- written by: evolved

## Directive

Clear the NPC or sign blocking the north tile at (19,9) and get past it by sidestepping, then resume the route.

## Returns when

Coordinates change to a tile beyond the original blocked tile, or 20 turns elapse; report the blocker location and the tested sidestep directions.

## Instructions

Use this when a press toward a tile opens dialogue and the coordinates do not change. Do the following in order: (1) Press A until context returns to 'overworld', checking state every 2 presses. (2) Note the blocking tile and its neighbors. (3) Try the two perpendicular directions and move one tile sideways if free. (4) Attempt the original direction again. (5) If the same NPC blocks again after two cycles, route around it through another adjacent tile. Track which tiles were blocked and which NPC dialogue appeared. Do not press A during overworld movement, because that can trigger the NPC again.
