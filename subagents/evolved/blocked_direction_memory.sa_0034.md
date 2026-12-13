# blocked_direction_memory

Tracks, per tile, which directions have already been verified as blocked (coords unchanged after a press), including one-way ledge constraints, so the agent never re-tries a known-blocked move and always picks an untried exit.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Track all failed directions per tile. Before each press, consult the record. When repeated coordinates appear for 6 or more steps, report the full blocked-direction table and suggest an untried direction or alternate route.

## Returns when

Coords changed to a new tile (return the new position and the updated blocked list), or all four directions are blocked from this tile (return the blocked list for re-planning).

## Instructions

Blocked direction memory: maintain a per-tile record of every direction tried and whether the move succeeded. Before pressing any direction, check the record. If the same direction has already failed from the current tile, skip it and pick an untried one. Write an entry every time a press results in no coordinate change. Expose the blocked list to the orchestrator whenever the agent has been on the same 1-3 tiles for 6 or more steps, so the orchestrator can route around it. Do not reset the record unless the agent has changed map or moved more than 5 tiles away.
