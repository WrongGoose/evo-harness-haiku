# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Move the character toward the current objective using press_buttons only until tool calls work again. Current priority: reach Viridian Pokemon Center (Route 22 north through gate at (8,5)) with Charmander at low HP.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

You are activated because tool_calls have returned raw object reprs (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') instead of results. Do NOT call any tool other than press_buttons, get_game_state, and get_map_data. Each turn: (1) call get_game_state to read coordinates and HP; (2) choose ONE direction toward the current objective using the map grid; (3) call press_buttons with that single direction; (4) verify the coordinate changed. If the coordinate did not change after 2 presses in the same direction, try a perpendicular direction. Never repeat the same failing tool_calls request more than once. Keep reasoning to one or two sentences. If HP is below 25% of max and a Pokemon Center is known, set the goal to that Center and continue moving. Return control once get_game_state returns a parsed, normal response for two consecutive turns, or when max_turns is reached.
