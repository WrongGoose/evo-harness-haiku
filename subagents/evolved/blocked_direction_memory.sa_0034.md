# blocked_direction_memory

Tracks, per tile, which directions have already been verified as blocked (coords unchanged after a press), including one-way ledge constraints, so the agent never re-tries a known-blocked move and always picks an untried exit.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Maintain a per-tile record of blocked directions and prevent repeated attempts at hard-blocked moves.

## Returns when

Coords changed to a new tile (return the new position and the updated blocked list), or all four directions are blocked from this tile (return the blocked list for re-planning).

## Instructions

Record every blocked press as (tile, direction, turn). When the same (tile, direction) has been blocked twice, mark it hard-blocked and refuse to select it again until the tile changes or an NPC moves. Expose the hard-blocked set to the orchestrator so it can pick an alternative route. Pay particular attention to NPC-occupied tiles such as the girl at (17,9) in ViridianCity.
