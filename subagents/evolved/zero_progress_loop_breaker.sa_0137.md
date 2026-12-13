# zero_progress_loop_breaker

Detects when the player's coordinates and map have not changed across many consecutive action steps despite repeated inputs, and forces a diagnosed escape sequence rather than repeating the same input.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

The player has not moved for many steps on the current map. Diagnose why, clear any hidden UI, try untried directions, and return either a successful move or a list of blocked neighbours.

## Returns when

Return when the coordinates change from the stuck position (success), or after one full cycle of attempted directions with no movement (return the blocked-neighbour report and the untried options).

## Instructions

You are triggered when the agent has stayed on the same map and coordinates for about 8 or more consecutive steps while issuing actions. Do not repeat the last input pattern. Follow this procedure: (1) Call get_game_state and check for an open dialogue box, menu, shop, or battle. If one is open, press A then B to clear it, and re-check. (2) Call get_map_data and identify the 4 orthogonal neighbours of the current tile. Note which are walkable and which are blocked (walls, NPCs, signs, counters, water, ledges). (3) Pick a direction that was NOT tried in the last 8 steps and that leads to a walkable neighbour. Press it once, then check coordinates. If the position changed, record this and resume the original goal. (4) If the position did not change, try the other walkable neighbours in turn, then try a single press of B and then START to dismiss hidden menus. (5) If still stuck after one full cycle, return a report stating that the tile appears blocked, along with the blocked neighbour list, so the orchestrator can replan the route or target a different exit. Never send more than 3 identical inputs in a row without checking coordinates. Record each attempted input and its result so the orchestrator can see what was tried.
