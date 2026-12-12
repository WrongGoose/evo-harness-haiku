# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Hard stall: the agent has been stuck for an extended period. Escape the tile and log blocked directions.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

Hard stall escaper. If the agent stays on the same tile for more than 10 steps, or 20 steps total with no coordinate change, take control. Use press_buttons directly: cycle through directions not recently blocked, and press A or B to clear any hidden dialogue. Stop when the position changes by at least 2 tiles or after 15 presses. Record which directions were blocked so the main agent does not retry them.
