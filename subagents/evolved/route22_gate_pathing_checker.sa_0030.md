# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

Compute one path to the gate from current coordinates. Return the next open direction to press. Do not rescan at unchanged coordinates.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Route22 gate pathing checker. Only check the path to the gate once per position change. If the path check says the next step is blocked, do not re-scan the map. Return the blocked direction and the best alternative open direction to the orchestrator, and let it press. Do not repeat map scans at the same coordinates. If the result has been the same for 2 consecutive calls, return 'no path, press alternative' immediately.
