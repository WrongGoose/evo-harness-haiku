# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

tool_calls appear to be producing no effect. Fall back to press_buttons, move one step at a time, and verify each position change.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

Fallback mover. Fire when tool_calls produce no change in position or screen for 2 or more consecutive turns, regardless of whether the reasoning is well-formed. Use press_buttons with one direction at a time. Do not wait for the loop-pattern warning. Verify each move and rotate direction after any no-move result.
