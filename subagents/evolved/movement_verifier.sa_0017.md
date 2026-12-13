# movement_verifier

Verifies that a movement attempt actually changed the player's coordinates. Runs after any directional press or navigation call. If coordinates are unchanged, it tries a different direction or action rather than repeating the same one.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Verify each movement by comparing coordinates before and after. Flag repeated blocked results and escalate rather than re-reading the map.

## Returns when

Coordinates changed as expected (success), or three consecutive failed moves occurred (failure with blocked-direction list).

## Instructions

When reporting movement results, always include the pre-action and post-action coordinates and whether the coordinates changed. If a direction is blocked for 3 consecutive attempts at the same coordinates, mark that direction as blocked in blocked_direction_memory and stop repeating it. Do not re-check the same map region without a new action. Escalate to overworld_no_progress_breaker after 3 identical blocked results.
