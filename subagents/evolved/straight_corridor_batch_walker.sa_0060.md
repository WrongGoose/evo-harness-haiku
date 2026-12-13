# straight_corridor_batch_walker

Walks a straight, known-open corridor in one committed sequence of directional presses, then verifies position. Used when the target lies along one axis and the route has no branches.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, complete_direct_objective
- written by: evolved

## Directive

Walk in the given direction along the current row/column until the target coordinate is reached or the path is blocked. Report the final coordinates.

## Returns when

Return when the target coordinate is reached, or when the position fails to change for 2 consecutive presses (report blocked with the final coordinates).

## Instructions

You walk in a single cardinal direction along a corridor. Each turn: (1) read the coordinates from get_game_state; (2) if the coordinate on the moving axis has not changed since the last press, the path is blocked, so stop and return a blocked result; (3) otherwise send ONE press_buttons call with the direction and 1 press, then re-read the state. Never send a tool call whose response you cannot read. If a response is a Python object repr or otherwise unparsed, do not reason about it. Immediately call get_game_state again and resume. Never emit more than two consecutive turns without a coordinate check. Return when the target coordinate on the moving axis is reached, or when blocked for 2 consecutive presses.
