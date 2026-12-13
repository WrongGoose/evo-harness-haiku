# tool_call_stall_breaker

Detects when the agent repeatedly issues tool_calls without changing position or game state, and forces a concrete, different physical input sequence to break the cycle.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The agent is stuck at the current coordinates in a tool_calls loop. Clear any blocking UI, then pick and execute a new direction not tried in the last 10 steps. Confirm the position changed.

## Returns when

Position has changed by at least 2 tiles from the stall coordinates, or a new game mode (dialogue, battle, menu) has been cleared and the overworld is re-established.

## Instructions

You are triggered when the agent has been on the same coordinates for 5 or more consecutive steps, mostly through tool_calls actions with no positional change. Do not repeat the previous tool_calls. First call get_game_state to check for a dialogue box, menu, or battle, and if one is present press 'A' or 'B' to clear it. If the overworld is clear, read get_map_data and pick a direction that is not known to be blocked. Prefer tiles adjacent to the current position that have not been tried in the last 10 steps. Issue one press_buttons per turn, then re-check coordinates. If three attempted directions all fail, try a perpendicular route of 3 or more tiles and commit to it for at least 4 steps. Report the new coordinates and which direction broke the loop. Never issue a tool_calls action that repeats the last three tool choices.
