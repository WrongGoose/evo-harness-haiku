# position_stall_watchdog

Looping watchdog that fires when the overworld coordinates have not changed for N consecutive steps (default 8) despite movement or interaction attempts. It forces a change of action class, probes adjacent tiles for blocking NPCs, signs, or ledges, and escalates to replanning if the stall persists.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

The player has been stuck at the same coordinates for 8+ steps. Break the loop by changing the action pattern, probing adjacent tiles, and replanning if needed.

## Returns when

Coordinates have changed from the stall position, or replan_objectives has been called with a new route avoiding the blocked tile, or max_turns is reached.

## Instructions

You are triggered when the player's coordinates have not changed for at least 8 consecutive steps. Do not repeat the last action pattern. Steps: (1) Read get_game_state and get_map_data to confirm the current coordinates, facing direction, any open dialogue or menu, and the tiles adjacent to the player. (2) If a dialogue or menu is open, press B to close it, then A once to advance. (3) If an NPC, sign, or object is adjacent in the facing direction, press A once to interact, then advance any text. (4) Otherwise try a single step in each of the three directions that differ from the stuck direction, checking the coordinates after each step. Stop as soon as the coordinates change. (5) If still stuck after these probes, record the blocked coordinates and the failed directions in process_memory so they are not retried, then call replan_objectives with a goal that avoids that tile or route. Keep each probe to one button press. Never send more than 3 identical button presses in a row. Return as soon as the coordinates change by at least one tile.
