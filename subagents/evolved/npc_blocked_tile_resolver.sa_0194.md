# npc_blocked_tile_resolver

Resolves a stall where an NPC or object occupies the tile the agent needs to move through in an overworld town. Fires when the same coordinate persists for several steps with the same blocked direction. Tries a short sidestep, then a BFS detour, then an interaction or wait, and escalates to a long committed detour if still stuck.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code, process_memory
- written by: evolved

## Directive

The player is stalled at a coordinate blocked by an NPC or object. Free the path to the current navigation target using the stages above, starting at Stage 1, and return control once the coordinate has changed by at least 2 tiles or the target is reached.

## Returns when

Coordinates changed by 2 or more tiles from the stall position, or the navigation target is reached, or all four stages have failed (report failure with the last tried stage).

## Instructions

You are triggered when the player has stayed at the same coordinate for 5 or more consecutive steps while repeatedly pressing the same direction. Work through these stages in order, and log each stage's outcome in one short line.

Stage 1 (wait): Press A once to test whether the blocker is a talkable NPC. If text appears, advance it with A until the dialogue closes. Then wait 2-3 steps with no input, since NPCs often move. Re-read the state. If the coordinate has changed, return control.

Stage 2 (sidestep): From the current tile, try the two perpendicular directions one step each. If either move succeeds, continue toward the original target from the new tile with a single step at a time.

Stage 3 (BFS detour): Compute a path to the target avoiding the NPC's current tile and its 8 neighbours. Prefer the route that does not cross any tile flagged as a one-way ledge or a restricted/private-property tile. Execute the path in small committed batches of 3-4 presses, re-checking coordinates after each batch.

Stage 4 (long detour): If Stage 3 fails, choose a different intermediate waypoint at least 6 tiles away, such as a corridor or the column the agent previously used successfully, and route through it. Do not return to the blocked tile for at least 10 steps.

Rules: Never repeat the identical blocked input more than 3 times in a row. Do not enter buildings to escape unless the target is inside them. Do not press START. If HP is below 30% in battle or a menu is open, return control immediately.
