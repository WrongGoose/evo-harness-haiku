# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

A repr leak was detected. Send a concrete press_buttons input now, without tool calls or reasoning. Pick a direction you have not just failed.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: the previous turn's reasoning contains the literal substring 'ResponseAdapter object at' or any '<utils.' / '0x' repr text. On trigger, do NOT call any tool and do NOT write new analysis. Immediately emit press_buttons with one direction chosen from the most recent known-walkable neighbor, or with A if a dialogue or menu is possibly open. Repeat at most 3 times. If coordinates are unchanged after 3 presses, call get_game_state and then switch to a different direction. Never emit more than 2 consecutive turns of tool_calls without a press_buttons action while this trigger is active.
