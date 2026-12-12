# stuck_cell_escape_prober

Looping subagent that is invoked when the player has not changed coordinates across several consecutive tool calls. It forces physical movement by trying a fixed, ordered set of directions, verifying coordinate change after each press, and returning the first cell that yields a new position.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Escape a stuck cell after 3 identical failed moves by switching to a lateral direction and verifying the new coordinates.

## Returns when

Return when coordinates change from the starting cell (report new coords and direction used), or after 12 turns / all four directions fail from the same cell (report blocked directions).

## Instructions

Trigger after 3 consecutive identical blocked moves from the same cell, not after a longer loop. The escape must change the cell, not repeat the direction. Prefer a lateral move (LEFT or RIGHT) before any other option. Log each escape attempt with coordinates before and after.
