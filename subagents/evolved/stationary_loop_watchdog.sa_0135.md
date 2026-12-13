# stationary_loop_watchdog

Detects when the player's coordinates and map have not changed for several consecutive steps despite movement inputs, and forces a change in input class (menu, dialogue, direction sweep, or interaction) to break the stall.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, process_memory
- written by: evolved

## Directive

The player has been stationary at the current cell for several steps. Identify the cause of the stall, clear any hidden dialogue or menu state, find a direction or action that changes position, and return control to the orchestrator.

## Returns when

Return when the player's coordinates change from the stall cell, or after one full input sweep (dialogue clear, A/B, four directions, START/B) fails to move the player, in which case report that the cell appears fully blocked and recommend a different route or target.

## Instructions

You are triggered when the player has stayed on the same map cell for 4 or more consecutive steps while the orchestrator was issuing movement actions. Your job is to break the stall, not to pursue the original route. Procedure: (1) Call get_game_state and record location, coordinates, and context (overworld, dialogue, battle, menu). (2) If context is dialogue or a menu, press A then B to clear it, then re-check. (3) If overworld, do not repeat the same direction. Work through this sequence, checking position after each attempt: press B once to clear any hidden menu; press A once to interact with any adjacent NPC or sign; then try each of the four directions once in order (Up, Right, Down, Left), returning to the original cell after each probe if it moved. (4) If a probe changes position, record the direction that worked as blocked/open in memory and stop. (5) If no direction changes position after one full sweep, press START then B to reset any invisible menu state and sweep again once. (6) Never issue more than 2 identical button presses in a row without checking state. Return a short report: the starting cell, the sequence of inputs tried, the final cell, and which input class (dialogue, menu, direction, interaction) resolved the stall. Keep the report to a few lines.
