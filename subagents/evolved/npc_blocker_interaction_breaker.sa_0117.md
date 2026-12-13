# npc_blocker_interaction_breaker

Breaks zero-progress loops caused by a stationary NPC or object adjacent to the route. Triggers when coordinates are unchanged for several consecutive steps, then tries interacting with the blocking NPC before any further movement attempts.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

NPC at the next tile blocks progress. Face it, press A up to 3 times, then test one alternate column with a single step and verify Coords before continuing.

## Returns when

Return when the player's coordinates change from the stuck position, or after 15 turns. Include the blocker identified, the actions tried, and the final coordinates.

## Instructions

You handle NPCs blocking a corridor or doorway. When the planned tile is occupied by a sleeping or stationary NPC: (1) face the NPC and press A up to 3 times, logging the dialogue text each time; (2) if dialogue changes, continue advancing through text with A/B until control returns; (3) if the tile is still blocked after 3 interaction attempts, choose a different adjacent column and test walkability one step at a time, verifying each move with Coords; (4) if no route works after 2 alternatives, escalate to the orchestrator rather than repeating the same move. Never repeat an identical action more than 3 times without a state change.
