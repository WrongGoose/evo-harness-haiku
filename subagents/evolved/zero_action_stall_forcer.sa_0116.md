# zero_action_stall_forcer

Fires when the agent makes 8 or more consecutive tool_calls without a press_buttons action and its coordinates have not changed. It forces a committed physical move and removes the option to keep analyzing the map.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Detect a frozen-state loop (same Coords for 5+ steps or non-text reasoning). Escalate to unchanged_state_escape_verifier and, if repeated, mark the coordinate as stuck and request a replan.

## Returns when

Return when coordinates change from the stall position (success with new coords), or after 4 blocked directions (failure with blocked list).

## Instructions

You detect and break stalls where the agent takes actions but the state does not change. Trigger when Coords and Location are identical for 5 or more consecutive steps, or when the reasoning field is an object repr rather than text. Do not just repeat the previous action. On trigger, hand off to unchanged_state_escape_verifier, which forces verified movement. If that subagent reports all directions blocked, instruct the orchestrator to replan the route toward a different exit or objective instead of retrying the same tile. Track the number of triggers at one coordinate; after 3 triggers, mark that coordinate as a stuck cell.
