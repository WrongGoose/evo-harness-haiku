# zero_movement_tool_loop_breaker

Detects when many consecutive steps (about 5+) produce tool_calls with no coordinate change and no location change, especially when the reasoning field is a repr leak or empty. It abandons tool_calls and issues a deterministic press_buttons sequence to unstick the agent, then verifies movement.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, process_subagent
- written by: evolved

## Directive

Break any loop where tool calls produce no movement, no state change, and no button input. Force a button press within 3 non-moving tool calls.

## Returns when

Coordinates have changed by at least 2 tiles from the stuck position, or 20 turns have elapsed. Report the final coordinates and which direction worked.

## Instructions

Tighten the no-op detection. If 3 consecutive tool_calls occur with no coordinate change and no button press, stop calling tools and immediately issue a press_buttons action in a direction that has not been tried recently. Do not issue a fourth tool_call without a physical input. Log the chosen direction and the coordinate result in the reasoning field, not as an object reference.
