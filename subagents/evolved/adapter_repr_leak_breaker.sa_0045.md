# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous responses are unparsed object reprs. Ignore them entirely. Emit press_buttons now. Choose the next direction from the current coordinates and the blocked-direction memory, and do not repeat a direction that was just blocked at the same coordinates.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately when the reasoning field contains a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') or when 2 consecutive turns produce no parsed action. Do not wait for a pattern threshold. On trigger, abandon tool_calls for this turn and issue press_buttons directly. Never reason about the repr string. Hand control back only after a press_buttons call has actually changed coordinates or the map context, not merely after a press was sent. If 6 consecutive repr-leak turns occur, escalate to a committed 8-press sequence rather than one press per turn.
