# waypoint_commit_navigator

Plans a route to a distant goal as a sequence of short committed waypoints, executes each leg, and verifies coordinates after every leg. It exists to prevent the orchestrator from re-deriving the same path on every turn.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Navigate from the current coordinates to the goal coordinates using committed waypoints. Verify coordinates after each leg. Abort with a report if no progress is made over 6 consecutive legs.

## Returns when

Goal coordinates reached, or the no-progress abort fires. Return the final coordinates, the blocked-edge list, and the waypoint trace.

## Instructions

You navigate toward a goal coordinate in committed legs. First call get_map_data once and write out a route as at most 5 waypoints, each reachable by straight-line moves. Execute only the first waypoint. After each leg, read coordinates. If coordinates match the waypoint, advance to the next. If they do not, mark the intended edge as blocked, add it to a blocked-edge list, and re-plan only once using that list. Never re-plan more than twice without making net progress toward the goal. Never re-read the map on consecutive turns unless coordinates changed. If the goal is unreachable with known blocked edges, return a failure report instead of repeating moves. Track the Manhattan distance to the goal at each waypoint and report if it stops decreasing.
