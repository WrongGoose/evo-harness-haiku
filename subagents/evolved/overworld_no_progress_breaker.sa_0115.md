# overworld_no_progress_breaker

Detects when the player's coordinates have not changed across several consecutive overworld actions and forces a concrete, different action (new direction, NPC/object interaction, or a rerouted waypoint) instead of re-analysis.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player has been stationary at the same coordinates for multiple steps. Break the loop by trying untested directions and interactions, logging each result, and return once coordinates change or all options are exhausted.

## Returns when

Coordinates change from the stalled position, or all directions and interactions have been tried and logged (then report the blocked state to the orchestrator).

## Instructions

You are triggered when the player has stayed on the same coordinates for 3 or more consecutive steps in the overworld. Do NOT re-read map rows or re-derive the blockage. Execute the following in order, one action per turn, checking coordinates after each: (1) Try each of the three non-blocked directions once by pressing the direction button (e.g., left, right, or back) and record whether coordinates change. (2) If all directions are blocked, press A once to interact with whatever is in front of you (NPC, sign, or object) and check for dialogue; advance dialogue with A/B. (3) If still stuck, press B to clear menus, then try a 2-step detour: move one free direction, then try north/the target direction again. (4) Record every tried direction and result in process_memory under key 'stall_attempts' so the same moves are not repeated. Always write a short plain-text sentence describing what you are doing and the result of each action. Never output raw object representations. Return control as soon as the coordinates change.
