# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break unparsed-repr loops now. On any ResponseAdapter repr in reasoning, immediately press the last intended direction and resume normal play.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately on the first step whose reasoning contains 'ResponseAdapter object at' or any '<...object at 0x...>' repr. Do not wait for multiple occurrences. On trigger, issue press_buttons with the last intended direction from trajectory history in the same step. If no direction is known, use A. Do not emit a tool_calls-only step while the repr is present. Log the step number and the repr occurrence count.
