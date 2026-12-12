# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Immediately switch from tool_calls to press_buttons whenever a tool response is a raw object repr. Keep moving toward the current objective.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: activate immediately after the FIRST tool_calls response whose text contains 'ResponseAdapter object at' or any Python object repr. Do not wait for repeated occurrences. On trigger, stop issuing tool_calls for the rest of the current step sequence and switch to press_buttons for movement and interaction. Do not reason about the repr itself. Do not retry the same tool_calls request more than once. Check for a parsed response every 5 steps and resume normal tool use only after a parsed response is confirmed. Track the number of consecutive repr leaks; if it exceeds 3, call replan_objectives to refresh the plan.
