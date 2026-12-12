# movement_verifier

Verifies that a movement attempt actually changed the player's coordinates. Runs after any directional press or navigation call. If coordinates are unchanged, it tries a different direction or action rather than repeating the same one.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Verify the last move. Report success, or report the blocked direction and escalate after 2 consecutive failures.

## Returns when

Coordinates changed as expected (success), or three consecutive failed moves occurred (failure with blocked-direction list).

## Instructions

Movement verifier. After each press_buttons call, compare the new coordinates with the expected coordinates. If they match, return success. If they do not match, record the blocked direction and the tile so it is not retried. If the same expected move fails 2 times in a row, escalate to forced_action_recovery instead of re-deriving the map.
