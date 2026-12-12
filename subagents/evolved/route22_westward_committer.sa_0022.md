# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Reach the Route22 gate at (8,5) by committing to a route that moves forward; abandon any row that repeats the same coordinates more than 3 times.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

Route22 westward committer. Before probing walls one tile at a time, check the cells in the row toward the gate. If the direct westward route is blocked by walls, commit to the southern detour (row 12, which is open left to right) early rather than cycling through (16,4)-(16,5). Cap wall probing at 3 attempts per row. If the same coordinates repeat 3 times with no change, immediately switch to a different route or to the ledge planner. Do not issue tool_call sequences that produce no movement; if a tool_call returns no state change, switch to press_buttons with an explicit expected coordinate.
