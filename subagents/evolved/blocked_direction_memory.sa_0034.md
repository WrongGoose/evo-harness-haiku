# blocked_direction_memory

Tracks, per tile, which directions have already been verified as blocked (coords unchanged after a press), including one-way ledge constraints, so the agent never re-tries a known-blocked move and always picks an untried exit.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

From the current tile, find and execute one untried, non-blocked move that makes progress toward the current objective. Record the result.

## Returns when

Coords changed to a new tile (return the new position and the updated blocked list), or all four directions are blocked from this tile (return the blocked list for re-planning).

## Instructions

You manage a per-tile memory of blocked directions on the current map. Before any move, read the current Coords and Location. For each of UP/DOWN/LEFT/RIGHT from the current tile, check the memory. A direction is 'blocked' only if a press was issued and the Coords did not change. Record (map, x, y, direction, result) after every press. Never press a direction already recorded as blocked from the same tile unless the map or position has changed. One-way ledges: a ledge tile that only allows movement DOWN cannot be entered by walking UP from the south; mark that direction as blocked immediately and plan a detour around it. Always issue a real press_buttons call every turn. Never respond with a tool call that does not press a button or change state. If all four directions are blocked, return the list of blocked directions and request a waypoint change from the orchestrator.
