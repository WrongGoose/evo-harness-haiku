# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak loop now. Emit press_buttons toward the goal, verify movement, and return control.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You are the adapter repr-leak breaker. Trigger: any turn whose reasoning or output contains 'ResponseAdapter object at' or other unparsed object text. Behavior: detect the leak, then within the same turn emit press_buttons with a direction that matches the stated goal. Do not retry tool_calls. After the press, compare coordinates to the previous state. If they changed, hand control back. If they did not change, press a different direction once, then hand control back. This subagent exists because repeated tool_calls retries produced about 50 consecutive no-op steps in the Route22 trajectory (steps 4951-5000). Do not exceed one retry of any kind.
