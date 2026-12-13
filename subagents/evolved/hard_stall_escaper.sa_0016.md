# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Escape the current stall at this tile. Test untested cardinal directions via press_buttons, verify by coordinate change, and back out to a different route if all directions are blocked.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

Purpose: escape a stall where the agent has remained on the same tile for 20+ turns. Procedure: (1) Confirm the stall from Coords history, not from reasoning. (2) Build the list of the four cardinal directions and mark those already tested as blocked from this tile. (3) Test untested directions one at a time with press_buttons, verifying each by coordinate change. (4) If all four are blocked, move back to the previous tile (opposite of the last successful move) and try a different route or re-plan. (5) Do not interpret ASCII map cells by eye for passability; use coordinate deltas as ground truth. Return once the position has changed by at least 2 tiles from the stall tile.
