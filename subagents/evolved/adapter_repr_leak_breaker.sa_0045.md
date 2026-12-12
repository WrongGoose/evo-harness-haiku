# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous turn produced an unparsed or repr-leaked response. Send press_buttons now in the last productive direction. Verify the coordinate change and return control once the position updates.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any single turn whose reasoning contains a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or whose action is tool_calls with no parsed result. Do NOT retry the same tool_call. Immediately issue press_buttons with the next direction toward the current objective. If the last successful move was in direction D, press D first. If there is no known direction, cycle RIGHT, DOWN, UP, LEFT. Return to the orchestrator after one successful position change or after 3 forced presses, whichever comes first. Never spend more than 2 consecutive turns on tool_calls without a position change.
