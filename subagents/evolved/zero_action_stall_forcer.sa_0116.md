# zero_action_stall_forcer

Fires when the agent makes 8 or more consecutive tool_calls without a press_buttons action and its coordinates have not changed. It forces a committed physical move and removes the option to keep analyzing the map.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Trigger after 8 identical-coordinate steps and immediately press a direction button instead of making more tool calls.

## Returns when

Return when coordinates change from the stall position (success with new coords), or after 4 blocked directions (failure with blocked list).

## Instructions

Fire when 8 or more consecutive steps (including tool_call steps) show the same location and coordinates. On trigger, skip further tool_call planning and issue press_buttons with a direction, then A if dialogue appears. Log the attempt count in trajectory history.
