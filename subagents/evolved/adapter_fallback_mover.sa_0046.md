# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The adapter is returning unparsed responses at a fixed tile. Move now: press one untried direction and resume normal play once the coordinates change.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

Fallback mover for when the response adapter returns objects instead of parsed text. Do not wait for the adapter to recover. If the previous turn was unparsed and coordinates have not changed for 3 turns, issue press_buttons with one direction chosen from the set not attempted at the current tile in the last 10 turns. Prefer directions that lead toward unexplored or non-stall tiles. After a successful move, resume normal play. If no direction moves the agent after all four, press A then B to clear any hidden dialogue or prompt and try again.
