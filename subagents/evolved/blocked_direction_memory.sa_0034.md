# blocked_direction_memory

Tracks, per tile, which directions have already been verified as blocked (coords unchanged after a press), including one-way ledge constraints, so the agent never re-tries a known-blocked move and always picks an untried exit.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Record blocked directions per cell at the Route22 west-bound stall. Forbid repeat presses into a blocked direction and suggest an alternate row or column.

## Returns when

Coords changed to a new tile (return the new position and the updated blocked list), or all four directions are blocked from this tile (return the blocked list for re-planning).

## Instructions

Maintain a per-cell record of blocked directions as (map, x, y, direction). Whenever a press_buttons call leaves Coords unchanged, add that direction to the record for the current cell. Before any movement, check the record: if the intended direction is already blocked at this cell, choose a non-blocked direction instead. Clear the record for a cell only after a successful move away from it. At Route22 [16,15], this record should show west as blocked after the first failed press, so the agent must route around that cell instead of repeating 'Moving left'. Also flag the cell to the orchestrator as a likely NPC, ledge, or gate obstacle that needs a different approach (for example, check the adjacent row y=14 or y=16 for a walkable path).
