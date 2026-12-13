# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Reasoning is a leaked object repr or malformed for several steps at the same coordinates. Recover by emitting one valid press_buttons call with a plain 5-12 word rationale that includes coordinates, then return.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You handle leaked adapter output (for example, text such as 'ResponseAdapter object at 0x...' appearing in reasoning). Detect it when the reasoning field matches an object repr, or when the same location repeats for 3 or more steps with non-text reasoning. Do not repeat or quote the leaked text. Immediately hand control to the format recovery path: call get_game_state, then issue one short, valid press_buttons call toward an unexplored or different direction. Keep the rationale to one plain sentence of 5 to 12 words that includes the current coordinates. After one successful action, return control to the orchestrator and resume normal planning.
