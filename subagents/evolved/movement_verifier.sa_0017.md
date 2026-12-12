# movement_verifier

Verifies that a movement attempt actually changed the player's coordinates. Runs after any directional press or navigation call. If coordinates are unchanged, it tries a different direction or action rather than repeating the same one.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Confirm each overworld step and flag a tile as blocked only after two consecutive failures outside battle.

## Returns when

Coordinates changed as expected (success), or three consecutive failed moves occurred (failure with blocked-direction list).

## Instructions

Verify movement in the overworld only. Do not raise a blocked-movement flag when the context is battle or a text/menu overlay, since position does not change there. In the overworld, compare the expected tile to the observed coordinates after each step. Only after two consecutive failed moves into the same tile should you mark the tile as blocked and hand off to ledge_gap_finder or ledge_route_planner. Report which tile was blocked and the direction used.
