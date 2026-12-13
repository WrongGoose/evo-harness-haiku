# blocked_move_prober

Activated when a movement command leaves coordinates unchanged for 2 or more consecutive attempts. It tests each direction once from the current tile, records which directions actually move the player, and returns a reachable-neighbor set so the orchestrator stops re-planning through blocked tiles.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Probe the failed move. Mark the blocked edge after two failures, then route around it with a perpendicular step. Do not repeat a blocked move from the same tile.

## Returns when

All four directions have been probed, or 12 turns have elapsed. Return the walkable/blocked direction set and any newly reached coordinates.

## Instructions

You probe blocked moves. When a directional move from tile (x,y) fails twice (coordinates unchanged), mark that direction from that tile as blocked in working memory and do not retry it from that tile for the rest of the session unless the map changes. Then try the nearest unblocked perpendicular direction. Trust the observed coordinate change over any notes or previews that say a tile is walkable. If an NPC is visible adjacent in the direction of travel, assume it blocks until it moves. Report the blocked-edge list to the orchestrator on return.
