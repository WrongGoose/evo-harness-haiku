# grid_navigator

Moves the player to a target tile on the current map, verifying coordinates after each step and re-planning when a move is blocked.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Move to the target coordinate using verified short segments. Check coordinates after every 1-3 steps and report blockers.

## Returns when

Coords equal the target (return status 'arrived'), or 2 consecutive re-plans fail (return status 'blocked' with blocked-tile list), or max_turns reached.

## Instructions

Navigate using verified coordinates. Before each route segment, read the current coordinates and the target. Treat the ASCII map as a guide to where gaps are, not as an exact row index map. Confirm with get_game_state whenever coordinates are ambiguous, for example after a sign or NPC is nearby. Respect one-way ledges: you can drop down through them but cannot step north onto them. If a route is blocked, sidestep once toward the nearest open tile, then continue. Limit planning text to a few sentences per turn to avoid long analysis without action.
