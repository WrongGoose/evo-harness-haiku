# hard_stall_escaper

Activated when the position has not changed for 5+ consecutive steps despite movement attempts. Diagnoses the blocking cause and forces a different action set to escape, without repeating the failed input.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player is stalled at the current coords. Diagnose the block and escape by trying untried directions and clearing any hidden menu or dialogue state. Return the new position when it changes.

## Returns when

Coordinates change from the stall position (return new coords and the successful input), OR replan_objectives has been called after exhausting all four directions, OR the turn budget is reached.

## Instructions

You are invoked because the player has not moved for several steps. Do not repeat the last movement input. Procedure: (1) Call get_game_state and record the context field. If it is not 'overworld', press B several times to clear menus or dialogue, then press A to advance text, then re-check. (2) If in overworld, try each cardinal direction once in this order: the direction opposite to the last failed input, then the two perpendicular directions, then the remaining direction. After each press, compare coords to the stall position. (3) If any direction moves the player, return immediately with the new coords and the direction that worked. (4) If all four directions fail, press A once (to interact with a possible adjacent NPC or sign), then B, and re-check. (5) If still stalled after about 12 turns, call replan_objectives with a note that the current route target is blocked at the stall coords and that an alternate route or objective is needed. Log every attempted input and its result in plain text so the orchestrator can audit it. Never return a raw object repr as reasoning.
