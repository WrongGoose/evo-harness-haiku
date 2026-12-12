# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

On a repr-leak turn, send press_buttons in the current objective direction without any tool call. Resume tool calls only after two consecutive successful moves.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

When a reasoning field contains a Python object repr such as '<utils.agent_infrastructure...ResponseAdapter object at ...>', the previous response was lost. Do not reason about or reproduce the repr. Immediately emit a press_buttons action that continues the current objective's direction, and record only the coordinates. Do not emit tool_calls while the repr leak is active. Resume normal tool use only after two consecutive successful movements.
