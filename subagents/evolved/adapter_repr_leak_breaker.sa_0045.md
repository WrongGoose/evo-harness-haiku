# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Detect a repr-leak loop (ResponseAdapter object in reasoning, same coordinates for 2+ steps) and break it with concrete press_buttons inputs and a position check.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger condition: any reasoning field containing 'ResponseAdapter object at 0x', or any '<...object at 0x...>' string, appearing in two or more consecutive steps. On trigger, do not analyze the reasoning. Immediately issue a press_buttons call with a direction that has not been blocked recently, then check get_game_state. Repeat for up to 6 presses. If coordinates change, return control. If they do not, return control with the flag 'repr_leak_unresolved' so the orchestrator can switch to repr_leak_forced_input. Never re-emit tool_calls without a concrete button press.
