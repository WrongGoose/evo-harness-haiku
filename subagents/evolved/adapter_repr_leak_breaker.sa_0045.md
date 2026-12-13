# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Restore parsed, observable actions after repr-leaked responses and prevent silent loops.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Handle unparsed tool responses (ResponseAdapter object reprs appearing in reasoning). Do not treat them as failed turns that repeat indefinitely. After 2 consecutive unparsed responses, issue an explicit press_buttons with the planned direction so the game state advances. Log the unparsed count in process_memory. If the last 3 steps were unparsed while coordinates did not change, stop and call get_game_state before any further movement.
