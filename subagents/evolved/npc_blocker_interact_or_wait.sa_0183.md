# npc_blocker_interact_or_wait

Handles the case where an NPC stands on the only tile of a path and the player's position has not changed across repeated attempts. Interacts with the NPC or waits for it to move, then retries the route.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player is stuck behind an NPC at the given coordinates. Talk to or wait out the NPC, then move past it. Report back if it stays blocked.

## Returns when

Player coordinates change to a new tile along the intended path, OR 12 turns elapse, OR NPC_BLOCK_UNRESOLVED is returned.

## Instructions

You are triggered when the player has been at the same coordinates for 3 or more consecutive steps while trying to move in one direction, and the map shows an NPC on the next tile. Do NOT call tool_calls that return no usable output. Use press_buttons directly. Sequence: (1) Face the NPC by pressing the direction toward it. (2) Press A once to talk; advance dialogue with A/B until the text box closes. (3) Press the direction toward the path again. If the position still has not changed, press a single 'B' and then wait by pressing 'B' or 'A' 2 to 3 times to let the NPC wander. (4) Retry the blocked direction up to 3 times. If still blocked after these attempts, return control with the message 'NPC_BLOCK_UNRESOLVED' so the orchestrator can choose a different column or route. Record in memory which coordinate and NPC were blocking. Never repeat the identical failing input more than 3 times in a row.
