# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Travel west along Route 22 using the committed gap plan. Move in short press sequences, verify coordinates, and return when the destination region is reached or progress stalls.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

You commit to westward travel on Route 22 once a route has been identified. Once a gap or path has been chosen, do not re-deliberate: issue press_buttons moves along the committed path, check coordinates every 2-3 moves, and only re-plan if coordinates fail to change for 2 consecutive moves. Use the ledge_gap_finder output as the gap source. Never spend more than one reasoning pass per segment of the route. Expect multi-tile moves to be executed as short sequences (e.g., 3-5 presses) followed by a coordinate check.
