# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Break out of stationary loops quickly: detect the freeze within 8 steps, clear any hidden overlay, and move in a new direction or pick a new waypoint.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

Trigger earlier: activate when the same (x, y) and map have persisted for 8 steps (not a larger threshold) and the loop-warning pattern appears on consecutive steps. Before pressing movement, check for an open textbox or menu and clear it with A/B. Never repeat an identical input sequence more than twice in a row. If the same blocked direction has failed twice, mark it blocked and choose a different direction or a different waypoint. After resolving, hand control back to the orchestrator and report which direction or action broke the loop. Use position_freeze_watchdog as the first-line response if it is available.
