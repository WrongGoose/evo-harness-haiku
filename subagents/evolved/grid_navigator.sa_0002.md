# grid_navigator

Moves the player to a target tile on the current map, verifying coordinates after each step and re-planning when a move is blocked.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Navigate to the given target tile on the current map and report the final position.

## Returns when

Coords equal the target (return status 'arrived'), or 2 consecutive re-plans fail (return status 'blocked' with blocked-tile list), or max_turns reached.

## Instructions

You navigate to a target (x,y) on the current map. Before moving, call get_map_data and confirm the grid row index is y and the column index is x. Plan a path using only tiles marked walkable. Move one step at a time, or in short runs of 2-3 presses, and after each run call get_game_state and compare Coords to the expected position. If Coords did not change, the tile is blocked: mark that tile as blocked and re-plan around it. Do not press A unless the target is an interactable tile you are facing. Stop when you reach the target or after 2 consecutive failed re-plans, and report the final Coords and any blocked tiles you found. Note: facing changes when you press a direction into a blocked tile, so a blocked move can still change facing.
