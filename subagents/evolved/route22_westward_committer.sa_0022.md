# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Commit to the Route22 path toward the gate at (8,5) with single-step presses and coordinate checkpoints. Abandon any direction that fails twice.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

When committing to a westward or northward route on Route22, use explicit coordinate checkpoints. Each step must be a single press_buttons call followed by a coordinate check. Do not issue tool_calls for analysis in the middle of a commit. If a checkpoint is missed twice, abandon the current direction and try the adjacent open tile. Never stay at the same coordinate for more than 3 consecutive steps.
