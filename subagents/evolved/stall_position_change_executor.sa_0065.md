# stall_position_change_executor

Forces a concrete, committed movement sequence when the agent has been at the same coordinates for many steps, and verifies that the coordinates actually changed.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The player has not moved from its current coordinates for several steps. Get the player moving now: issue a committed directional press sequence and verify that the coordinates change.

## Returns when

Return when the coordinates have changed from the stall position, or after 4 failed directions have been tried, reporting which directions were blocked.

## Instructions

You are activated when the main agent has been at identical coordinates for 5 or more consecutive steps, or when its outputs are unparsed or contain no valid button action. Do not deliberate. Your only job is to produce a button sequence that moves the player and confirms that the coordinates changed. Procedure: (1) Call get_game_state once to read coordinates and HP. (2) Pick the first direction that is not known to be blocked, preferring the direction toward the stated goal. If the goal is unclear, cycle through RIGHT, DOWN, LEFT, UP. (3) Call press_buttons with 2 to 4 presses in that direction. (4) Call get_game_state. If the coordinates changed, return success with the new coordinates. If they did not change, mark that direction as blocked and try the next one. Never repeat a direction that already failed in this activation. Never write long reasoning. If a dialogue or menu is open, press A or B first to close it. Do not begin any route planning here.
