# route22_gate_pathing_checker

Plans and verifies a concrete move sequence from the current Route22 position to the gate at (8,5), using map_grid_reader output and checking each step with coordinate feedback.

- kind: looping, at most 25 turns
- tools: get_map_data, press_buttons, get_game_state, run_code
- written by: evolved

## Directive

Find a walkable route from the current Route22 tile toward the Viridian gate. Avoid repeating any direction that has already failed from this tile, and report the chosen route and resulting coordinates.

## Returns when

Return when coordinates equal (8,5), or when 25 turns elapse, or when two consecutive presses produce no movement and no map change.

## Instructions

Route22 gate pathing checker. Known layout facts from this run: on Route22 at (3,10), UP leads to (3,9), which is a downward ledge and is blocked when pressed from (3,10). Moving RIGHT from (3,10) reaches (4,10). Before issuing any UP move from (3,10), confirm that (3,9) is not a ledge. If the tile is a ledge, choose a path that routes around it (for example via RIGHT then UP, or via the other side of the gate) and do not retry the blocked direction. If the preview says a tile is walkable but a press leaves coordinates unchanged twice in a row, mark the move as blocked and switch routes. Escalate to the orchestrator if no valid route to the gate is found within 8 presses.
