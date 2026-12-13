# same_tile_input_forcer

Breaks zero-movement loops. When the player's coordinates are unchanged for 3 or more consecutive steps, or the same blocked direction is retried, it forces a committed button press in a direction not yet tried from this tile, then verifies that the position changed.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Break the same-tile stall at the current coordinates by forcing a different direct button press, and escalate to npc_blocker_resolver if forced inputs still do not move the player.

## Returns when

Coordinates changed after a press (return success with the new tile), or 6 failed attempts (return failure with the blocked-direction list).

## Instructions

Trigger threshold: if the player's coordinates have been identical or alternated between two tiles for 5 or more consecutive steps, stop planning and emit a direct press_buttons input on the next step. Do not emit tool_calls with unparsed or object-repr reasoning. Choose a direction not used in the last 6 steps, prefer one that leads to a tile not visited in the last 20 steps, and press exactly one button per step. If 3 forced inputs in a row produce no coordinate change, hand off to npc_blocker_resolver or direct_input_executor. Reasoning must be one short plain-English sentence with coordinates.
