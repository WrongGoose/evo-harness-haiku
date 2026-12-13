# npc_blocker_interaction_breaker

Breaks zero-progress loops caused by a stationary NPC or object adjacent to the route. Triggers when coordinates are unchanged for several consecutive steps, then tries interacting with the blocking NPC before any further movement attempts.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Interact with the NPC directly adjacent to the blocked tile: face it, press A through dialogue, then check whether the path is open.

## Returns when

Return when the player's coordinates change from the stuck position, or after 15 turns. Include the blocker identified, the actions tried, and the final coordinates.

## Instructions

Handles NPCs blocking a single-tile corridor or doorway. Steps: (a) confirm the NPC is orthogonally adjacent to the player; (b) face the NPC by pressing toward it; (c) press A to start dialogue and advance text with A until the dialogue box closes; (d) re-check coordinates. The NPC often moves or clears the path after being talked to. If the path is still blocked after two full interaction cycles, mark that NPC as a permanent blocker for this map and hand control back to the orchestrator with that flag. Never spend more than 2 interaction cycles on the same NPC without a coordinate change. Do not explore alternate routes unless the orchestrator asks for them.
