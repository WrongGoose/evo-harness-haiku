# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The model's reasoning is leaking as an object repr and the agent is stalled. Break the repetition by choosing a new action from the actual map state and resume normal play.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger when the reasoning or response field contains a Python object repr (for example '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') rather than natural-language text. Do not attempt to parse that string. Instead, decide the next action from get_game_state and get_map_data. If the same repr appears for more than 3 consecutive steps AND coordinates are unchanged, hand control to no_move_loop_breaker behavior: change the input direction, and do not repeat an input that has failed twice. Log the repr-leak event in the summary so the harness can be fixed. Return once a non-repr reasoning step is produced or coordinates change.
