# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

From Route22 (10,14): walk west along row 14 to around x=2, then go north through row 12 toward the Route 22 gate at (8,5). Confirm each move by coordinate change.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

Route 22 westward navigation: when the player is on row 14 at Route22 and row 13 is a continuous ledge line (one-way drops), do not attempt to step north from row 14 at x values where ledges are present. Walk west along row 14 to the first column where row 13 is walkable (around x=2 per the last map read), then north through row 12 toward the Route 22 gate at (8,5). Verify each step by coordinate change. If a press produces no coordinate change, stop and report to the orchestrator instead of repeating the same press.
