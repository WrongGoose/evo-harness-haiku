# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Move one tile at a time toward the current target using verified coordinates, and heal first if HP is critically low.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

Fallback mover for when the model's reasoning is unavailable or contains an object repr. Read the map grid around the current coordinates and choose the first walkable tile on the planned route. Move there with press_buttons. Confirm the new coordinates with get_game_state. If HP is below 25%, do not continue exploring. Instead, route toward the nearest heal location. Return after the position changes or after 5 failed attempts.
