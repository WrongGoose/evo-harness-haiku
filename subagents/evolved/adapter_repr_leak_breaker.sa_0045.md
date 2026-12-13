# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the response-parsing leak now. Send press_buttons immediately and report the coordinate change in plain text. Do not emit tool_calls until the reasoning field is readable again.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any turn whose reasoning is a raw object repr (e.g., '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object'), or any 2 consecutive turns with that leak. Behavior: do NOT call tool_calls or deliberate. Immediately issue press_buttons with the direction that moves the player toward the current objective, and keep the reasoning to one plain sentence that states the coordinates before and after. If the coordinates do not change after 2 presses in the same direction, switch to a perpendicular direction. Return to normal mode only after 3 consecutive turns with a clean, parsed reasoning field and a changed position.
