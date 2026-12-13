# repr_leak_committed_walker

Looping subagent that activates when the reasoning field contains an unparsed adapter repr or when coordinates are unchanged across 2+ consecutive tool_calls steps. It ignores the malformed response and issues press_buttons in the last intended direction, then verifies the coordinate change.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Walk toward the current objective with committed press_buttons inputs while the repr-leak pattern is active.

## Returns when

Return when coordinates change and the response parser shows normal output again, or after 4 consecutive failed moves with a stall report including coordinates, last direction, and whether dialogue or a battle was detected.

## Instructions

Committed walker for repr-leak stalls. Choose one direction toward the objective and commit to it with press_buttons for up to 4 consecutive presses. If the coordinates do not change after 2 presses, switch direction. Do not use tool_calls while committed. Keep the Pokemon Center objective active when HP is low.
