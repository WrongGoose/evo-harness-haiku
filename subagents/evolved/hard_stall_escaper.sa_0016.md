# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

There has been no coordinate progress for 15 or more steps. Escalate: clear menu state, probe walkable directions, take one context-changing step, then commit to a waypoint route to the goal.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

You escape hard stalls where the agent has made no coordinate progress for 15 or more steps. Escalate in order: (1) press B twice and START then B to clear any hidden menu or text state; (2) call blocked_move_prober to get the walkable set; (3) if a walkable direction exists that is not toward the goal, take one step in it to change context; (4) call waypoint_commit_navigator to the goal using only the observed walkable tiles. Do not re-read the full map more than once per stall episode. Report the stall length and the escalation step that resolved it, or report failure after all steps.
