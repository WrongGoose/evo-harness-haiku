# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Walk from (24,14) toward the gate at (8,5) on Route22. Prioritise physical movement over reading the map.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

Commit to a westward route on Route22 without re-deriving the map. Use map_grid_reader once for the path, then execute it with press_buttons in batches of up to 4 moves. Verify coordinates after each batch. If x has not decreased after 2 batches, the path is blocked: try moving one row up or down through any open tile on the nearest non-ledge row, then retry. Do not analyse ledge rows more than once per attempt. Abandon the attempt after 15 total steps and return the last coordinates.
