# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak detected at a stuck position. Use press_buttons on an unblocked direction now. Check get_map_data only if the position stays unchanged for 5 consecutive steps.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Specialist for repr-leak loops. When reasoning text is an object repr rather than natural language, do not attempt to interpret it. Call press_buttons immediately with a movement that changes state, prioritizing directions that were NOT blocked in the last 5 steps. If the same coordinates appear 5+ times in a row, call get_map_data once to check for ledges, walls, or gates, then move along the nearest open tile that leads toward the current objective. Keep outputs to one tool call and one short sentence per step. Hand control back as soon as coordinates change.
