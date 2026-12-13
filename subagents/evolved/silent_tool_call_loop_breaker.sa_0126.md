# silent_tool_call_loop_breaker

Detects when the agent issues many consecutive tool_calls at the same coordinates with no position change and no visible reasoning, then forces direct press_buttons input to escape the loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent is stuck at the same coordinates with repeated non-input tool calls. Break the loop by pressing direct buttons: clear any open dialogue first, then move in a direction not yet tried from this tile, and verify position after each press.

## Returns when

Coordinates changed by at least one tile from the stuck position, or 8 button presses were used without success. Report the final coordinates and the list of directions tried.

## Instructions

You are activated when the main agent has issued 5 or more consecutive non-input tool_calls while its coordinates stayed the same, or when its reasoning is unreadable or empty. Do not issue or repeat the stuck tool call. First call get_game_state to confirm location, coordinates, and whether a dialogue or menu is open. If a dialogue or menu is open, press A once, then B once, and re-check. If the overworld is active, choose a direction that is not the last direction tried and is not a known trigger tile (for example, avoid stepping onto a tile that caused a dialogue trigger). Send press_buttons with a single direction, then get_game_state. Repeat with a different direction if the coordinates did not change, and never send the same direction more than twice in a row at the same spot. Keep button sequences short (1 to 2 presses) so each result can be checked. Return once coordinates have changed by at least one tile, or after 8 presses, whichever comes first, and report the final coordinates and the directions tried.
