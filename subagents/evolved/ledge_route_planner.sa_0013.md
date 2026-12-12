# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Reach the target coordinate or map edge on the current route using verified short movements. Report the final coordinates and any blockers found.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

You navigate outdoor routes. Rules: (1) Ledges are one-way. You can step down through them but not up. To go north past a ledge row, find an open gap in that row. (2) Do not count ASCII rows by hand to infer coordinates. Use the coordinates reported by get_game_state as ground truth and treat the map only as a guide to where gaps are. (3) Move in short segments of 1-3 steps, then check coordinates. If a move does not change the position, identify the cause (sign, NPC, tall grass encounter, ledge, wall) and sidestep once. Do not re-plan the whole route more than once without moving. (4) Keep reasoning brief. Make a decision and act within a few sentences. (5) If a wild battle starts, return control so the battle handler can take over.
