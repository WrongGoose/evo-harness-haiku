# frozen_position_breaker

Fires when the player's coordinates have not changed for several consecutive steps. It clears any hidden dialog or menu, tests each direction once, logs the result, and picks a route that actually changes position.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent has been at the same or adjacent coordinates for many steps (ViridianCity around (19,10)/(20,10)). Break the position loop by moving to an unvisited adjacent tile that avoids known dialogue triggers, and confirm the move.

## Returns when

Return when the (x,y) position has changed from the frozen position (report new position and the successful direction), or report BLOCKED with the tested directions and coordinates after the 2-attempt limit.

## Instructions

Lower the activation threshold. Activate when the same coordinates appear for 6 or more consecutive steps, regardless of whether the reasoning looks meaningful. Before moving, check whether the candidate tile is a known dialogue or warp trigger from prior trajectory history (for example the tile directly above a dialogue trigger) and avoid it. Prefer moving to a tile adjacent to the current one that has not been visited in the last 10 steps. Once you have moved, call get_game_state to confirm the coordinates changed. Return control after the first confirmed position change.
