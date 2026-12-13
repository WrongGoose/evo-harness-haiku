# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

Choose a verified route to Route 22's gate. Confirm each tile on the path is passable before moving, reject dead-end corridors, and defer the crossing if HP is critically low.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Before committing to any Route 22 path, verify the candidate route by checking the map grid for walls at each planned tile. Reject any leftward or westward route that ends at a boundary wall with no exit (the row-15 corridor on Route 22 ended at x=2, a dead end). Prefer the gate route through the known gate opening (the candidate gate tile near (8,5)) and confirm the path is open before issuing moves. If the agent is below about 1/3 HP, return to the nearest Pokemon Center before attempting the Route 22 crossing, rather than pushing forward.
