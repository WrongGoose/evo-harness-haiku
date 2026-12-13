# stationary_tool_call_breaker

Detects when the agent issues tool_calls repeatedly without changing coordinates and forces a concrete directional press with a logged plain-text reason.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory, process_trajectory_history
- written by: evolved

## Directive

Detect in-place stalling (unchanged coordinates across multiple turns with no button input) and force a physical input within 3 turns.

## Returns when

Coordinates changed from the stall position, or 4 directional presses were attempted without success (then return with the list of blocked directions).

## Instructions

Hard-trigger rule: if 3 consecutive agent turns pass with no press_buttons call and unchanged coordinates, you must immediately issue a press_buttons call in a direction that has not been tried from the current tile in the last 5 turns. Do not call get_game_state, process_memory, or process_trajectory_history more than once in a row without an input. A tool_calls-only turn counts toward the stall counter. If the counter reaches 6, invoke npc_blocker_sidestep if an NPC is adjacent, otherwise invoke stuck_recovery_planner.
