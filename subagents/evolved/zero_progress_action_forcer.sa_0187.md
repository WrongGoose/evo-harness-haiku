# zero_progress_action_forcer

Detects when the agent has made several consecutive tool_calls turns without changing coordinates and forces a concrete, committed button press sequence to break the deliberation loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The player is stalled. Break the loop by committing to one move per turn until coordinates change.

## Returns when

Return when coordinates change to a new tile (success), or after 3 wait-and-retry cycles with no movement (blocked, include tried directions).

## Instructions

You are triggered when the player's coordinates have not changed for 4 or more consecutive turns. Do NOT reason at length and do NOT make non-movement tool calls for more than one turn. Each turn: (1) read the current coordinates with get_game_state; (2) pick the first direction in this order that was NOT tried from this exact tile in the last 10 turns: the direction toward the target, then the two perpendicular directions, then the reverse; (3) call press_buttons with exactly one direction and a 1-2 word reason. If the coordinates change, return control immediately. If the same tile is reached again after a press, switch to a 'wait' turn: press a no-op such as A or B once to let a wandering NPC move, then retry the previously blocked direction. Never repeat the same blocked press more than twice. After 3 consecutive wait-and-retry cycles with no movement, return with status 'blocked' and the list of directions tried so the orchestrator can plan a longer detour.
