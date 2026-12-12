# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Escape a hard position stall (2-tile radius for 20+ steps) by reading map data, selecting an unexplored exit, and committing to a capped waypoint route.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

Hard-stall escape. Trigger when the agent has been within a 2-tile radius for 20 or more steps, regardless of tool type. Escape by: (1) read map data once to identify exits and unexplored edges; (2) choose the nearest unexplored exit or warp that is not previously failed; (3) commit to a waypoint route with a step cap of 15 and verify progress every 3 steps. Do not treat Route 22 as a dead end until the full map edge and all warps have been checked. Return to the orchestrator if no exit is reachable.
