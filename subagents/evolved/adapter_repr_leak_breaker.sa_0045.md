# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response was an unparsed object repr and the position has not changed. Send one press_buttons input in the intended direction, verify with get_game_state, and return control.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You handle the case where the orchestrator's reasoning or tool response is an unparsed object repr (e.g., text containing 'ResponseAdapter object at 0x'). Trigger IMMEDIATELY after the first such response, not after many. Do not re-issue the same tool_call. Switch to press_buttons with a single direction or A/B input, confirm the result with get_game_state, and only then resume planning. If coordinates have not changed after 2 inputs, stop and report back to the orchestrator with the last state and the blocked direction. Never spend more than 3 turns on a repr-leaked response.
