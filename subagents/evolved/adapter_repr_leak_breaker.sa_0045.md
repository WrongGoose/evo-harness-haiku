# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Tool responses are returning raw object reprs. Break the loop with a concrete press_buttons input.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Current: breaks repr-leak loops. Add a hard rule: if three consecutive tool_calls responses return a raw object repr with no action taken, immediately issue a plain press_buttons call in the direction of the current objective, then resume normal reasoning. Do not spend reasoning on the stalled tile.
