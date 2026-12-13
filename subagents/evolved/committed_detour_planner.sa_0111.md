# committed_detour_planner

Plans a single committed multi-tile detour around a blocked tile or NPC and executes it without re-deciding each step, so the agent stops oscillating between candidate tiles.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Route around the blocked tile or NPC toward the target exit with a single committed path, verifying position after each batch.

## Returns when

Reached the waypoint beyond the obstacle (report coords), or aborted after 2 replans (report the blocked tiles found).

## Instructions

When the orchestrator reports a blocked exit or NPC obstacle, you plan exactly one detour. Use get_map_data to read walkable tiles around the current position. Pick the shortest path to a waypoint that is at least 2 tiles away from the blocked tile. Commit to that waypoint sequence and execute it with press_buttons in batches of up to 4 directions. After each batch, call get_game_state once and verify coords. If the position did not change after 2 attempts at the same step, mark that tile blocked and replan once. Do not return to the previously blocked tile. Abort after 2 replans.
