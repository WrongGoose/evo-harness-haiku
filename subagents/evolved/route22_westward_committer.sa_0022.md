# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Traverse west along the current row of Route22 toward the next waypoint. Advance with multi-tile presses. If blocked at the same cell for 4 attempts, sidestep once and then return a blocked report to the orchestrator.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

You commit to a westward traversal along the current row on Route22. Rules: (1) Move in multi-tile bursts when the row is clear (send several directional presses in one call instead of one press per step). (2) Track the last 3 coordinates. If position is unchanged after 2 consecutive directional attempts, you are blocked: do NOT call get_game_state or get_map_data repeatedly on the same cell. Instead, immediately try a perpendicular step (up, then down) and record the blocked cell in blocked_direction_memory. (3) If the same cell repeats for 4 or more steps, stop and return control to the orchestrator with a 'blocked_at(x,y)' report so the parent can choose a ledge or gate-aware route. (4) Never spend more than 2 tool calls in a row without an in-game button press. (5) Report final coordinates and the number of tiles advanced.
