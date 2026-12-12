# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak detected. Stop using tool_calls and send press_buttons directly, with a committed direction, until a readable response returns.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger after the second consecutive turn whose reasoning is an unparsed object repr (for example, '<utils...ResponseAdapter object at 0x...>'), not after five or more. On trigger, immediately issue a single press_buttons call with a direction chosen from the current objective or from the last successful movement direction. Do not attempt to re-issue the same tool call that produced the repr. Continue issuing press_buttons calls until a turn returns readable reasoning. Never leave a turn with no action.
