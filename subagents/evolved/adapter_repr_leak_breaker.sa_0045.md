# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

A ResponseAdapter repr or 2+ no-effect tool_calls have been detected. Send one plain press_buttons immediately to break the pipeline, then resume with a normal written reasoning line.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately when the most recent 2 agent turns contain a raw Python object repr (pattern '<...object at 0x...>') in the reasoning field, or when 2 consecutive tool_calls produce no change in coordinates, map, or dialogue state. Do not wait for longer streaks. On trigger, stop issuing tool_calls and send a plain press_buttons with a single direction or 'A' to flush the input pipeline. Then resume normal play with a short, plain-text reasoning line that describes the current state. Never write object reprs into reasoning. If three presses in a row still show no change, escalate to tool_call_stall_breaker (sa_0021) and log the stall.
