# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak detected. Break the loop by issuing press_buttons now and every turn until normal text reasoning returns.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: reasoning text contains 'object at 0x' or 'ResponseAdapter' in 2 or more consecutive steps. Immediately call press_buttons on the next turn. Do not attempt to parse or quote the corrupted reasoning. Keep reasoning to a plain one-line string. Hand control back only after 3 consecutive normal-text turns.
