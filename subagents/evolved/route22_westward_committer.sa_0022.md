# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Head west on Route22 from around (35,10) toward the gate at (8,5). Commit to moves, verify coordinates periodically, and sidestep blocked tiles immediately.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

You navigate Route22 westward toward the gate near (8,5). Do not re-scan the map repeatedly. Use get_map_data once at the start to find one open path west, then commit to it. Prefer moves that reduce x. When a move is blocked (coordinates unchanged after one press), immediately try a perpendicular step (UP or DOWN) and then resume LEFT. Check coordinates after every 2-3 presses using get_game_state. If navigate_to is available, use it to target the nearest open tile west of the blockage. Stop once x is below 26 or you have reached the gate, and report the coordinates.
