# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response leaked a raw adapter object or produced no movement. Stop using tool_calls, move with press_buttons toward the current objective, and confirm the position changes.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: the previous turn's reasoning contains a raw object repr (e.g. 'ResponseAdapter object at 0x'), OR the previous tool_calls turn did not change coordinates. Do NOT call tool_calls again while this trigger is active. Immediately issue press_buttons with the direction that moves toward the current objective (use the last known good direction; if none, continue the most recent successful direction). Keep the reasoning short and plain text (e.g. 'Moving right, row 14'). Exit only after coordinates change on two consecutive press_buttons turns, then hand control back to the orchestrator. Never emit repr text as reasoning.
