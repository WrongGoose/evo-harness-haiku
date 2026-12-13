# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

Cross Route22 westward along row 15 using the straight corridor walker. Report the coordinates when the western boundary is reached.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Route22 westward movement is a straight corridor with no branches between the gate and the western exit. Do not re-plan or re-query the map at each tile. Use straight_corridor_batch_walker in direction LEFT, and only check the coordinate after each press. If the coordinate does not change for 2 presses, look for a trainer or NPC in the adjacent tile and handle it through the battle subagents before continuing.
