# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Replace the repr-leak loop with explicit directional button presses, and move the character off the current tile within 3 steps.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Improved trigger: activate when the reasoning field matches a Python object repr (for example 'ResponseAdapter object at 0x') OR when the same coords repeat for 3+ consecutive steps. Once active, the subagent must emit a real press_buttons action every turn with a one-sentence plain-language intent that names a direction. It must never return the repr string as reasoning. If the same coords persist for 6 steps after the first intervention, it hands control to repr_leak_ledge_detour_forcer.
