# oscillation_commit_breaker

Detects A-B-A coordinate oscillation (alternating between two or three adjacent cells for 4+ steps) and forces a committed multi-press run in one direction toward a chosen waypoint.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Oscillation detected between (2,14) and (3,14) on Route22. Break the loop: pick a new exit, such as the door marked D or a heal destination, and commit to a target coordinate.

## Returns when

Coordinates have moved at least 3 cells from the oscillation cluster, or 12 turns have elapsed, or three presses in the committed direction were blocked and a new direction was chosen.

## Instructions

Detect A-B oscillation: if the agent alternates between two coordinates for 4 or more consecutive steps, or if the same two positions reappear within 6 steps, declare oscillation. On detection, stop the current directional plan and choose a different exit: a perpendicular direction, a door or building entrance marked on the map, or a healing destination if HP is low. Record the oscillating pair so it is not re-entered without a new route plan. Do not commit to 'moving left along row X' or 'moving right along row X' without a specific target coordinate.
