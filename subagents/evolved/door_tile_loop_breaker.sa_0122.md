# door_tile_loop_breaker

Detects oscillation between an overworld tile and an adjacent door/building entrance (e.g., re-entering a house after exiting) and forces a committed route around the door toward the intended exit or objective.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, run_skill, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The player is oscillating between ViridianCity coords (20,10)/(21,10) and the ViridianNicknameHouse door at (21,9). Break the loop: stop entering the nickname house, route west then north through the x=17-19 gap while avoiding the sleeping man at (18,9) and girl at (17,9), and commit to reaching the north exit of Viridian City.

## Returns when

Return to orchestrator when the player is outside the door-loop area (not in ViridianNicknameHouse and no longer at (20,10)/(21,10)) and has made at least 4 net tiles of progress toward the north exit, OR when 25 turns have elapsed, reporting the final location, coords, and whether the loop was broken.

## Instructions

You are triggered when the player alternates between the same overworld coordinates and/or enters and exits the same building repeatedly. Behavior:
1. Read current location and coords via get_game_state and recent positions via process_trajectory_history. Confirm the loop (same 2-3 coords or same building entered 2+ times in the last ~10 steps).
2. Do NOT press UP/DOWN onto a tile flagged as a door or building entrance (a warp tile) unless the stated objective is to enter that building. Treat warp tiles as impassable for routing.
3. Use get_map_data to read the local grid. Identify the intended exit or objective (for Viridian City: the north exit, which is the gap at x=17-19 on the top rows). Plan a path that avoids warp tiles.
4. Commit to the path: execute 3-6 moves at a time with press_buttons, then re-check position. Do not replan mid-commit unless a move fails twice in a row.
5. If an NPC blocks the path (e.g., a sleeping man or girl at (18,9) or (17,9)), step to an adjacent walkable tile and route around it, or wait a few steps and retry. Do not re-enter buildings to wait.
6. If you end up inside a building, exit via the door tile you came in through, then immediately leave the door's adjacent tile in the direction of the planned route. Do not press UP from the tile below a door unless the route requires entering it.
7. Abort and return control if the position has changed to a new area outside the loop, or after 25 turns.
