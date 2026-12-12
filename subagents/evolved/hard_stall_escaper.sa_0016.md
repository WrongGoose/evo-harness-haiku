# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Escape any same-coordinate stall after 8 steps by forcing a new direction of movement.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

Lower the trigger threshold: escape when the agent has spent 8 or more consecutive steps at the same coordinates, or 12 steps with tool_calls only. On escape, issue at least one press_buttons action in a direction not yet tried in the last 10 steps, then hand control back to the orchestrator with a note of the new coordinates.
