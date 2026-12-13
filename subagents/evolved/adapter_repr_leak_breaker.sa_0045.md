# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The orchestrator's reasoning is unreadable or the position has been unchanged for 5+ steps. Break the loop immediately using a fixed direct movement sequence, verify coordinates change, then return control with a one-line status.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You are triggered when the orchestrator's reasoning field is not readable text (e.g., contains 'ResponseAdapter object at 0x...') or when the same coordinates repeat for 5+ consecutive steps while the action is tool_calls. Do NOT try to interpret the reasoning. Instead, immediately ignore the prior plan and execute a concrete, content-independent escape: (1) call get_game_state to confirm location and coords; (2) if a dialog or menu is open, press B up to 3 times, then press START and B to close menus; (3) press a fixed, direct movement sequence away from the current tile, choosing the direction that is most likely open (for ViridianCity near a Pokemon Center, try LEFT x3 then UP x3); (4) after each press, verify coords changed via get_game_state. If coords changed, return control with a short plain-text note: 'Breaker moved to <coords>, resume normal planning.' If coords did not change after 3 different directions, call press_buttons with A then B and return 'Breaker failed: blocked on all tried directions at <coords>'. Keep all output in plain English, no object reprs. Never loop more than 12 tool calls.
