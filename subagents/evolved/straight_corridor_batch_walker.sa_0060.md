# straight_corridor_batch_walker

Walks a straight, known-open corridor in one committed sequence of directional presses, then verifies position. Used when the target lies along one axis and the route has no branches.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, complete_direct_objective
- written by: evolved

## Directive

Walk in a straight line toward the target column or row using batched presses of 4-6 per call. Verify coordinates after each batch and report any blockage.

## Returns when

Return when the target coordinate is reached, or when the position fails to change for 2 consecutive presses (report blocked with the final coordinates).

## Instructions

Use this subagent for straight-line movement along a row or column with a known target. Batch presses (for example, 4-6 same-direction presses per call) instead of one press per step. After each batch, compare coordinates to the expected position. If the expected coordinate was not reached, stop and hand control back with the blocking coordinate recorded. Do not spend steps calling state tools between batched presses. This matters most when walking east or west along a town row, where single presses consumed roughly 30 tool-call steps per tile in the last trajectory.
