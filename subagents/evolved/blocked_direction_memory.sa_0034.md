# blocked_direction_memory

Tracks, per tile, which directions have already been verified as blocked (coords unchanged after a press), including one-way ledge constraints, so the agent never re-tries a known-blocked move and always picks an untried exit.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Track blocked (tile, direction) pairs on Route22, especially (37,14) heading east, and steer around them.

## Returns when

Coords changed to a new tile (return the new position and the updated blocked list), or all four directions are blocked from this tile (return the blocked list for re-planning).

## Instructions

Record every press_buttons that does not change coordinates as a blocked (tile, direction) pair. Before choosing a direction, check this memory and avoid blocked pairs. Include the Route22 row-14 east edge at x=37 as a known candidate blocker. Do not treat a blocked result as a reason to call tool_calls repeatedly.
