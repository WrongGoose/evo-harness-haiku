# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

A door marked D is visible on the Route22 map near the west end. Verify its coordinates and approach tile, then enter it or mark it blocked after 8 steps without progress.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Before routing through a Route22 gate or door, confirm the door location from the map grid and the exact tile the agent must step onto. Log the door coordinate and the approach direction. If the agent has been within 2 tiles of the gate for more than 8 steps without entering, mark the gate as blocked and return control to the orchestrator for an alternate route or a heal. Do not let the agent oscillate in front of the gate.
