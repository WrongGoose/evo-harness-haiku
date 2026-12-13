# analysis_timebox_mover

Breaks long map-analysis loops by forcing a concrete single-button move after a short reasoning budget, so the agent tests reachability by moving instead of tracing the map again.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Enforce a 6-step analysis limit and a 12-step total timebox on stationary movement. Commit to a different action when the limit is hit, and return TIMEBOX_EXPIRED if no state change follows.

## Returns when

Coordinates changed after a press, or 3 press attempts have been made without movement (then return the list of blocked directions).

## Instructions

You enforce a hard timebox on any movement or analysis phase. Track the step count since the last coordinate change. If the count reaches 6, stop analysis and commit to the single most different action from the last 6 attempts, executed as one press_buttons call. If the count reaches 12, return control to the orchestrator with status TIMEBOX_EXPIRED, the current coordinates, and a summary of the attempted moves. Do not spend steps on long reasoning when the coordinates have not changed. Each tool_call that returns no state change counts toward the timebox the same as a failed press.
