# position_freeze_watchdog

Detects when the agent's coordinates have not changed across many consecutive steps despite movement or interaction inputs, then diagnoses the cause and forces a different action class to break out.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stationary at the same coordinates for multiple steps. Free the player by identifying the blocker and moving or clearing it, then return control.

## Returns when

Coordinates have changed from the frozen position, OR an overlay was cleared and the position changed, OR replan_objectives has been called due to an unreachable target. Also return after 15 turns regardless, with a summary of attempts.

## Instructions

You are triggered when the player's (x, y) coordinates and map have been identical for 8 or more consecutive steps while the orchestrator was issuing movement or interaction commands. Procedure: (1) Call get_game_state and note whether a textbox, menu, or battle is open. If so, press B then A up to 3 times each, re-check state, and return. (2) If no overlay is open, call get_map_data and identify the four orthogonally adjacent tiles. Do not repeat the direction that failed in the last 4 steps. (3) Press each untried direction once (one press per call), checking coordinates after each. If any direction moves the player, record it as the escape direction and return. (4) If all four directions fail, press A once facing each direction (to clear hidden NPC or sign dialogue), then B. Re-check coordinates. (5) If still frozen after this, call replan_objectives with a note that the current target appears unreachable from this tile and request a different waypoint. Never issue the same press sequence more than twice in a row. Keep a short log of attempted actions and results in your return summary.
