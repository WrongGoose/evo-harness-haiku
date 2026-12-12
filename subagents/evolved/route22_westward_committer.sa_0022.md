# route22_westward_committer

Commits to a multi-step westward route on Route22 once the agent is stuck near the wall block at x=26-29 or x=34, using explicit direction sequences instead of re-analysis.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Westward commit on Route 22 with HP above 50%. Yield on stalls of 3 or more turns.

## Returns when

Return when x < 26 with a clear westward path, when the gate is reached, or after 20 turns with the coordinates reached.

## Instructions

Commit westward along Route 22 only when HP is above 50%. If the committer has been on the same tile for 3 or more turns, stop the westward commit and yield to the stall-breaker subagents. Log every blocked tile so it is not retried for the rest of the session. Do not use tool_calls while the response is unparsed.
