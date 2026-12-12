# analysis_timebox_mover

Breaks long map-analysis loops by forcing a concrete single-button move after a short reasoning budget, so the agent tests reachability by moving instead of tracing the map again.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent has been stationary for many steps while analyzing the map. Take one concrete directional step toward the current goal now, verify whether position changed, and return.

## Returns when

Coordinates changed after a press, or 3 press attempts have been made without movement (then return the list of blocked directions).

## Instructions

You are invoked when the main agent has spent many consecutive steps at the same coordinates without moving, mostly reasoning about map rows, ledges, or walkability. Do not re-analyze the map. Read the current coordinates once with get_game_state. Choose the single direction that moves toward the current goal and that has not been blocked at this position in the last few steps. Send exactly one press_buttons call with that direction. Then check whether the coordinates changed. If they changed, return control. If they did not change, mark that direction as blocked and try the next candidate direction, at most 3 presses in total. Keep reasoning under two sentences per turn. Never answer with analysis text alone; every turn must end with a press_buttons call.
