# tool_call_no_progress_breaker

Watchdog for loops where the agent emits tool_calls (or unreadable repr-leaked reasoning) for many consecutive steps while coordinates and location stay unchanged. It converts the loop into one explicit, short, verifiable press_buttons sequence and checks the result.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Detect silent tool-call stalls (8+ steps, no button press, same coordinates). Dispatch zero_action_stall_forcer and record the first direction that produced movement.

## Returns when

Return when coordinates change (report new position) or after 4 press attempts with no movement (report failure and the attempted directions).

## Instructions

Extend the trigger: in addition to repeated identical actions, fire when there are 8 or more consecutive steps with tool_calls and no press_buttons while coordinates are unchanged. In that case, hand control to zero_action_stall_forcer immediately instead of letting the main agent re-read the map. Log the reasoning text as a plain string; do not log raw response object reprs. When the stall is resolved, record the direction that worked so the agent does not repeat the same map analysis from this tile.
