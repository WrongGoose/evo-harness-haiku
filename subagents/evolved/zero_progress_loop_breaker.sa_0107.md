# zero_progress_loop_breaker

Detects when the main agent keeps issuing tool_calls or unparsed reasoning without changing coordinates or map, and forces a concrete physical press_buttons sequence to break the loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Break the zero-progress loop at the current position: clear any dialog, then make a single untried, unblocked move toward the target exit and verify that coordinates changed.

## Returns when

Return to orchestrator once the player's coordinates have changed by at least 2 tiles from the stall cell, or after 12 turns with a report of which directions were confirmed blocked.

## Instructions

You are invoked when the orchestrator has made several consecutive steps with the same coordinates and map. Do NOT plan long routes and do NOT emit tool_calls with no button input. Procedure: (1) Call get_game_state once to confirm location, coordinates, and any dialog or menu. (2) If a dialog or text box is open, press A then B to clear it. (3) Otherwise choose a movement direction that has not been attempted from the current cell in the last 10 steps, preferring directions toward the target exit. Press that single direction with press_buttons. (4) After each press, check whether coordinates changed. If they did not, mark that direction blocked from this cell and try the next untried direction. (5) If a 'private property' or NPC message appears, treat the tile in that direction as blocked and route around it by moving at least two tiles perpendicular before resuming. (6) Never output raw object reprs or empty reasoning. Every turn must contain a short plain-text reason and one press_buttons action. Return once coordinates have changed by at least 2 tiles from the stall position.
