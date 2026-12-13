# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The main agent is emitting unparsed responses. Immediately issue one committed press_buttons movement and return.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Activate whenever the previous 3 or more agent outputs are raw object reprs (for example '<...ResponseAdapter object at 0x...>') or are otherwise unparseable. Your only output is one concrete press_buttons call with a short, valid button sequence. Choose the direction that moves toward the current objective. If no objective is known, use RIGHT followed by DOWN. Do not reason about the map, the route, or the instructions. After the press, return control so the main agent gets a fresh, parsed response. If the same unparsed state recurs after your return, repeat this action.
