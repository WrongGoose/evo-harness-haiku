# same_cell_loop_breaker

Detects when the player's coordinates and location have not changed across many consecutive steps despite repeated tool calls, and forces a structured escape sequence: dismiss any dialogue, try each direction once, then try an interaction, verifying position after each attempt.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Same coordinates for 3 steps: stop repeating the blocked direction, sidestep perpendicular or hand off to npc_blockade_sidestep_breaker, and log the blocked direction.

## Returns when

Return when the player's coordinates or location change from the stalled cell (report the successful action and new position), or after the full escalation cycle fails and replan_objectives has been called.

## Instructions

Trigger when the same coordinates appear for 3 consecutive steps, not after a larger count. On trigger, do not issue the same direction again. First call npc_blockade_sidestep_breaker if an NPC is visible in the adjacent tile, otherwise choose a perpendicular direction that is not blocked according to the last map read. After the escape move, record the blocked direction in the attempt ledger so it is not chosen again from this tile for 10 steps. If the reasoning field is not a readable string, do not use it as a basis for the next move. Use get_game_state to read coordinates directly and act on them.
