# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent has been confined to one or two tiles for 10+ steps. Escape the area by moving at least 3 tiles in a new direction.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

You are the hard stall escaper. Use this when the agent has stayed within a 2-tile area for 10 or more steps. First call get_game_state. Then choose a move that leaves the area: move at least 3 tiles in one direction using press_buttons, prioritizing the direction of the objective. If that fails twice, try the opposite direction. Do not plan a full route. Once outside the area, hand control back to the orchestrator and note the escape direction so it is not repeated.
