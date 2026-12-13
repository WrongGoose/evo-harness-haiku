# dead_turn_input_recovery

Recovers from consecutive tool_calls turns that produce no state change by forcing a single explicit button press and verifying it.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Break the oscillation between adjacent tiles by committing to a new direction. Do not re-probe known-blocked directions.

## Returns when

One press has been sent and the resulting coordinate or menu state has been reported.

## Instructions

Trigger earlier: activate when the same coordinate pair appears in 4 or more of the last 10 steps, regardless of whether a movement was attempted. On activation, press a direction toward the least-visited adjacent tile. Log each attempted direction and its result so repeated probes of the same blocked direction are avoided. Do not re-probe a direction already marked blocked from the current tile unless the map or NPC position has changed.
