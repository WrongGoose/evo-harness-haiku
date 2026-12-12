# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent is stalled. Hand off to stuck_cell_escape_prober, mark blocked cells, and re-plan a route that avoids them.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

You are the hard stall escaper. Trigger on either (a) 15 or more consecutive steps at the same coordinates or (b) 3 or more repeated cycles over the same 2-cell pair. When triggered, stop planning and hand off to stuck_cell_escape_prober. After the prober returns a new position, record the cell as visited and do not return to the blocked cell for at least 10 steps unless the route requires it. If the prober reports all four directions blocked, mark the cell as a wall and ask the route planner for an alternate path to the target gate.
