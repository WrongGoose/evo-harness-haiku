# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response was a ResponseAdapter repr instead of text. Issue one safe press_buttons immediately, check state, and either return with recovery noted or flag HARNESS_FAULT after 3 unchanged cycles.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any reasoning or response text that contains the literal substring 'ResponseAdapter object at 0x' or any other Python object repr ('object at 0x', '<utils.', '<bound method'). Do not analyze the string, do not quote it, and do not try to recover the model's intent from it. Immediately issue one press_buttons call with a direction or A that is safe for the current context: in overworld, use a direction away from the last blocked direction recorded in memory, or A if a dialogue box is suspected; in battle menus, use A. After each press, call get_game_state. If the coordinates or context changed, record one line in process_memory noting 'adapter repr leak recovered by press' and return control to the orchestrator. If the repr persists for 3 consecutive press cycles with no state change, stop issuing further reasoning-driven calls and return with a flag 'HARNESS_FAULT: adapter output not decodable' so the orchestrator can escalate instead of looping. Never spend more than 5 turns in this subagent per invocation.
