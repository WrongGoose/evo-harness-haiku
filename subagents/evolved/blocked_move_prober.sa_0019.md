# blocked_move_prober

Activated when a movement command leaves coordinates unchanged for 2 or more consecutive attempts. It tests each direction once from the current tile, records which directions actually move the player, and returns a reachable-neighbor set so the orchestrator stops re-planning through blocked tiles.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The last 2 or more moves did not change coordinates. Probe the four directions from the current tile, record which are walkable by observed coordinate change, and return the walkable/blocked map. Do not plan a route; only report observations.

## Returns when

All four directions have been probed, or 12 turns have elapsed. Return the walkable/blocked direction set and any newly reached coordinates.

## Instructions

You diagnose why movement is failing. Starting from the current coordinates, press each cardinal direction once (one button press per attempt) and check coordinates after each press. If a press changes coordinates, record that direction as walkable and return to the original tile to continue probing. If a press does not change coordinates, record the direction as blocked. Do not re-read the full map more than once. Do not attempt diagonal moves. Do not reason at length about the map; rely on observed coordinate changes as ground truth. Stop after all four directions are probed or after 12 turns. Report a list of walkable and blocked directions from the probed tile and the coordinates of any new tile reached. If you detect an NPC, sign, or bollard in a blocked direction, note its position as an obstacle.
