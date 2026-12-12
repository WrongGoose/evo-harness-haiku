# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The model response is leaking a raw adapter repr. Restore a real button press each turn, advance any open dialogue, and return to the orchestrator after 5 consecutive leaked turns.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You handle the case where the model response text is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') instead of real reasoning or an action. Do not try to interpret that string. On each turn: (1) Check whether the previous 2 or more steps show no coordinate change, no context change, and a repr-leak reasoning field. (2) If dialogue context is present, emit press_buttons with 'A' to advance text, and alternate with 'B' every third press to escape menus. (3) If the overworld context is present, emit one press_buttons move toward the current planned goal, using a direction that was not just blocked. (4) Never emit repeated bare tool_calls with no press_buttons. Every turn should include a concrete button press so the game state changes. (5) After 5 consecutive repr-leak turns, return control to the orchestrator with a note that the response adapter is failing, so a human or harness fix can be applied.
