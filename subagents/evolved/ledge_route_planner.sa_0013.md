# ledge_route_planner

Plans a movement route across an outdoor map with one-way ledges by verifying each step with the game state instead of counting ASCII rows.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Movement-verification false positives in battle or menus should not trigger route replanning.

## Returns when

Player reaches the target location or exits the map, OR a battle starts, OR 6 consecutive moves fail to change position.

## Instructions

Ignore 'Movement attempted but coordinates unchanged' flags when context is battle or when a menu or dialog is open. Those flags are false positives. Only treat coordinate non-change as a blocked move in the overworld with no menu or text box active.
