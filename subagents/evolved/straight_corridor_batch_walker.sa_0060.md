# straight_corridor_batch_walker

Walks a straight, known-open corridor in one committed sequence of directional presses, then verifies position. Used when the target lies along one axis and the route has no branches.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, complete_direct_objective
- written by: evolved

## Directive

Walk the straight corridor toward the target using batched press_buttons calls of 4-6 presses, verifying Coords once per batch.

## Returns when

Return when the target coordinate is reached, or when the position fails to change for 2 consecutive presses (report blocked with the final coordinates).

## Instructions

Straight corridor batch walker. When moving along a straight row or column with no visible obstacles, send batched presses of 4-6 in the travel direction in a single press_buttons call instead of one press per turn. After each batch, read Coords. If the batch moved fewer tiles than expected, stop and report the blocking tile. Do not interleave status-check calls that produce no movement; limit verification to one get_game_state call per batch.
