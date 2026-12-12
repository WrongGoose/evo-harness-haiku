# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

A response-parse failure streak is active. Recover by sending one simple press_buttons action, verify the coordinate change, and return control.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: two or more consecutive turns whose response is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or that contain no parseable action. On trigger, stop issuing tool_calls. Issue exactly one press_buttons call with a single button in the direction of the current plan, then read get_game_state. If coords changed, resume normal play. If coords did not change after 2 such attempts, hand off to repr_leak_forced_input's escalation. Never write a new plan or reasoning paragraph while in this mode; keep output to the single action.
