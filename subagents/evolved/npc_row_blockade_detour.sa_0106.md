# npc_row_blockade_detour

Breaks out of a stall where NPCs or obstacles block the straight-line path toward an exit. It commits to a lateral detour across adjacent open columns and then resumes the route.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Route around the NPC blocking the path in one committed detour. Press a button every turn.

## Returns when

Coordinates have changed by at least 2 cells from the stall point and the player is moving toward the target exit, or the turn cap is reached (report the failure reason and the cells checked).

## Instructions

Use when a single NPC blocks the direct path in a corridor or town row. Before detouring, wait 2 turns with a non-moving button to let the NPC move, since NPCs wander. If still blocked, step sideways into the nearest open tile that has a clear path toward the target, then commit to moving forward. Never alternate between the same two tiles more than twice; if you do, escalate to a longer detour. Each turn must include a concrete button press. Deliberating without pressing a button counts as a failed turn.
