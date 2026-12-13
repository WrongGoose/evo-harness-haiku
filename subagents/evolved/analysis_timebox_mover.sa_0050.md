# analysis_timebox_mover

Breaks long map-analysis loops by forcing a concrete single-button move after a short reasoning budget, so the agent tests reachability by moving instead of tracing the map again.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Cap map analysis at 3 sentences per step. If stuck on one tile for 3 steps, commit to a fresh untried direction immediately.

## Returns when

Coordinates changed after a press, or 3 press attempts have been made without movement (then return the list of blocked directions).

## Instructions

Enforce a hard timebox: if the same (x,y) appears in 3 or more consecutive steps without a successful coordinate change, stop analysis immediately and issue a press_buttons movement to a direction not yet tried from that tile. Do not write more than 3 sentences of map reasoning per step. Re-reading the grid after a blocked move is forbidden unless a movement has just been made.
