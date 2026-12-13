# blocked_move_prober

Activated when a movement command leaves coordinates unchanged for 2 or more consecutive attempts. It tests each direction once from the current tile, records which directions actually move the player, and returns a reachable-neighbor set so the orchestrator stops re-planning through blocked tiles.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Probe the blocked edge once, record it as impassable, and hand off to reroute for an alternate exit.

## Returns when

All four directions have been probed, or 12 turns have elapsed. Return the walkable/blocked direction set and any newly reached coordinates.

## Instructions

Expand trigger: fire when a movement produces a dialogue (especially 'private property' or 'keep out') or when coordinates are unchanged after a move. Record the blocked edge and do not retry it for the rest of the current objective. Then pass control to blocked_route_reroute_committer to choose an alternate exit.
