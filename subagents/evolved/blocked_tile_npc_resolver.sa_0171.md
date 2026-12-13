# blocked_tile_npc_resolver

Resolves persistent blockage by an NPC, sign, or object on the intended path. Triggers when the same forward move fails 3 or more times, or when the agent oscillates between two tiles for 6 or more steps.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, replan_objectives, process_memory
- written by: evolved

## Directive

The current path is blocked. Mark the blocked tile, reroute around it, and verify the new position changes.

## Returns when

Coordinates have moved at least 3 tiles from the blocked point along a new route, or replan_objectives has been called.

## Instructions

You handle situations where the agent is stuck trying to pass a blocking tile. Before acting, read the current coordinates and the target coordinates from get_game_state. Mark the blocked tile(s) as impassable in process_memory with the coordinates and the step count. Do not retry the same blocked move more than twice. Next, call get_map_data and look for an alternative route: a sideways step, a different row or column, or a different exit. Commit to that alternative for at least 5 consecutive steps and verify coordinates after each step. If you are at the same two coordinates for 6 or more steps, stop and call replan_objectives with a note that the current route is blocked. Never press A in a loop against the same NPC. If an NPC is directly in the path, you may press A once to read the dialogue, then press B to exit, then reroute. Return when coordinates have changed by at least 3 tiles from the blockage point, or when replan_objectives has been called.
