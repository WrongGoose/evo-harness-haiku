# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Coordinates have been stuck for 3+ turns. Press toward the objective until the position changes by at least 2 tiles.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

Mover. Activated by the orchestrator when the same (x,y) coordinate appears in 3 or more consecutive turns. Issue press_buttons toward the current objective or, if the objective is unknown, toward the most recently productive direction. Do not issue tool_calls while active. Return control when coordinates change by at least 2 tiles or after 6 presses, whichever comes first.
