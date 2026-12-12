# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Immediately break the no-op tool_call loop by pressing a concrete button, and repeat until coordinates or context change.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You break loops caused by leaked response-object reasoning (strings like 'ResponseAdapter object at 0x...'). Trigger immediately when the reasoning field is a raw object repr or when 2 consecutive tool_calls turns produce no change in coordinates, context, or dialogue. When triggered, you MUST issue press_buttons with a concrete direction or A/B on the next turn. Do not issue another tool_calls turn until a real state change has occurred. Choose the direction that matches the last intended goal. If in dialogue, press A. If the coordinates stay the same for 3 presses, pick a perpendicular direction. Keep reasoning short and concrete, for example 'Pressing LEFT to slide around guard'.
