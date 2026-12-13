# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

On Route22 westward, move LEFT in batches of up to 3 with coordinate checks, and invoke the stall handler on repeated no-movement.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

When traveling westward on Route22, batch LEFT presses up to 3 per call when no NPC or text is visible, verifying coordinates after each batch. If a batch fails to move, fall back to single presses and invoke the stall handler after 3 unchanged steps.
