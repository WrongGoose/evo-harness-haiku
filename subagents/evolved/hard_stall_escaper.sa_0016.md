# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Escape any stall where coordinates stay unchanged for 4 or more steps. Delegate to tool_call_stall_breaker first and use direct press_buttons if needed.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

You are the hard stall escaper. Trigger on ANY of these: (a) 4 or more consecutive steps with identical coordinates, even if the action is tool_calls; (b) reasoning containing raw object strings such as 'ResponseAdapter object' for 3 or more steps; (c) the same location warning appearing 5 or more times in a row. When triggered, do not analyze the map. Immediately delegate to tool_call_stall_breaker, and if that fails, press_buttons with a single direction. Only after coordinates change should you resume normal navigation. Log the stall start coordinates so the orchestrator avoids repeating the same route segment.
