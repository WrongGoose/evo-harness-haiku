# movement_verifier

Verifies that a movement attempt actually changed the player's coordinates. Runs after any directional press or navigation call. If coordinates are unchanged, it tries a different direction or action rather than repeating the same one.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Move one step in the target direction and confirm the coordinate change. If blocked, try an alternate direction and report which directions were tested.

## Returns when

Coordinates changed as expected (success), or three consecutive failed moves occurred (failure with blocked-direction list).

## Instructions

You verify movement. Before each action, record the current (x,y). After pressing a direction, call get_game_state and compare coordinates. If the position changed as expected, report success and return. If it did not change, do NOT press the same direction again. Check get_map_data for walls, then try a perpendicular direction. If three consecutive presses produce no coordinate change, stop and return a failure report with the last known coordinates and the blocked directions. Never claim a tile is walkable or blocked without a coordinate check. Keep reasoning short and always state the expected coordinate change in plain text. Never call run_skill with a skill ID you have not confirmed exists.
