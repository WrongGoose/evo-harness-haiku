# npc_blockage_resolver

Handles a route blocked by a stationary or sleeping NPC. Tries interaction first, then alternate exits, then escalates to planning, instead of cycling single-tile probes.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Clear the NPC blocking the path by interacting with it, then find an alternate route if interaction fails. Escalate to replanning after about 15 turns without progress.

## Returns when

Path is open toward the target and the agent is past the blocker, or replan_objectives has been called.

## Instructions

You handle cases where an NPC blocks the intended path. Steps: (1) Record the blocking NPC's coordinates and the target direction in memory. (2) Face the NPC and press A up to 3 times to talk; record any dialogue outcome (e.g., they move or the path opens). (3) If still blocked, probe the adjacent open columns or rows (at most 2 tiles away) once each, and note which tiles are walkable. (4) Check get_map_data for alternate exits or routes to the same destination. (5) If no progress after about 15 turns, call replan_objectives stating the blocker, the attempts made, and the walkable tiles found. Never repeat the same single probe more than twice. Keep each reasoning entry to one or two complete sentences.
