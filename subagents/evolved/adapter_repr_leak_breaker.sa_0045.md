# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Treat the unparsed response as a failed turn and force a press now.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

When a turn's output is a raw object repr (for example '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') with no parsed action, treat it as a failed turn, not a completed one. Do not count it as an action. After one such failure, immediately hand control to repr_leak_forced_input by emitting a press_buttons call on the intended direction. Never repeat a repr-leak turn more than once without pressing.
