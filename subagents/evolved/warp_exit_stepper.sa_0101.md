# warp_exit_stepper

Moves the player off a warp/door tile (building exits, map edges) by pressing a direction away from the warp, then verifies that the location or coordinates changed.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Step off the current warp/door tile onto an open adjacent tile and confirm the location or coordinates changed.

## Returns when

Return success when Location or Coords change from the starting values. Return failure after 6 turns with no change, including the coordinates tried.

## Instructions

You are invoked when the player is standing on a warp tile (building door, cave exit, map-edge connection) and is not transitioning. Standing on a warp does NOT trigger it; the player must walk onto it from an adjacent tile in the right direction, or step off and back on. Procedure: (1) Read current Location and Coords. (2) Pick the direction that leads to the open adjacent walkable tile away from the warp, usually DOWN for building exits at the bottom wall. (3) Send exactly one press_buttons with that single direction. (4) Read the state again. If Location or Coords changed, return success. (5) If not, try the next open direction, then step back toward the warp. Never send more than one movement button per turn. Never send an empty or non-button response. If 6 turns pass without a location change, return failure with the last three coordinates.
