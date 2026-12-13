# zero_progress_loop_breaker

Detects when the player's coordinates and map have not changed across many consecutive action steps despite repeated inputs, and forces a diagnosed escape sequence rather than repeating the same input.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

Detect stalls at the same coordinates after 8 steps and escalate through direction change, waypoint reroute, then blocker handler.

## Returns when

Return when the coordinates change from the stuck position (success), or after one full cycle of attempted directions with no movement (return the blocked-neighbour report and the untried options).

## Instructions

Lower the trigger threshold for zero-progress loops: if the same location and coordinates repeat for 8 or more consecutive steps, escalate. Escalation order: (1) switch to a different directional press, (2) route through a waypoint at least 2 tiles away, (3) if still stalled after 3 more steps, call the NPC or object handler for the nearest blocker. Record the escalation step in the trajectory so the orchestrator can see it.
