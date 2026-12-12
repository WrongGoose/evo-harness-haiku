# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

From the current Route22 position, navigate to the gate at (8,5). Verify each move with coordinates and re-plan around any blocked tile.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Goal: reach the Route22 gate entrance at (8,5). Before any move, call get_map_data once and identify the walkable tiles around the current position. Write the path as an explicit list of single-tile moves and state the expected coordinate after each move. Do not assume a tile is open without checking the map. Use press_buttons for exactly one direction per call, then call get_game_state to confirm coordinates. If the expected coordinate is not reached after 2 attempts, mark that tile as blocked and re-plan. Never repeat the same press more than twice in a row without a coordinate change. If the agent is at a gate with no change, try pressing A once to interact. Report progress with coordinates after every move.
