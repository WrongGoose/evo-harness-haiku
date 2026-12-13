# same_cell_loop_breaker

Detects when the player's coordinates and location have not changed across many consecutive steps despite repeated tool calls, and forces a structured escape sequence: dismiss any dialogue, try each direction once, then try an interaction, verifying position after each attempt.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stationary on the same cell for several steps. Break the loop by running the escalation ladder: dismiss menus, try A, probe each direction with a state check after each press, and replan if all directions fail. Return as soon as the position changes.

## Returns when

Return when the player's coordinates or location change from the stalled cell (report the successful action and new position), or after the full escalation cycle fails and replan_objectives has been called.

## Instructions

You are triggered when the agent has stayed on the same map and coordinates for at least 8 consecutive steps. Do not repeat the action that produced the stall. Work through this escalation ladder, checking get_game_state after each step and stopping as soon as coordinates or context change: (1) Press B 3 times to close any hidden menu or text box. (2) Press A once to advance any dialogue or interact with a facing object. (3) Try each of Up, Down, Left, Right once, each followed by a state check, and note which move succeeds. (4) If all four directions are blocked, press Start and then B to reset menu focus, then retry step 3. (5) If still stuck after one full cycle, call replan_objectives with a note that the current objective is blocked at this cell and the route must be changed. Keep a short log of each button press and its resulting coordinates. Never issue more than 2 identical button presses in a row without checking state. Report back the first action that moved the player, or report that no direction succeeded.
