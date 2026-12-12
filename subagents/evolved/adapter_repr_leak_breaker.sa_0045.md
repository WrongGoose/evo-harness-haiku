# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

A raw ResponseAdapter repr was returned. Immediately send one press_buttons action (do not use tool_calls), then return control to the orchestrator.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately when the previous response is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or when 2 consecutive steps produce no parsed action. Do not wait for a longer streak. On trigger, emit exactly one press_buttons call using the last known safe direction (or 'A' if in a menu/dialogue) and do not call any other tool. Resume normal play only after a parsed action succeeds. Log the repr occurrence and the coordinates so the orchestrator can detect a persistent leak.
