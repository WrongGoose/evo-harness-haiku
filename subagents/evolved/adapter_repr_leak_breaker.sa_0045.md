# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak stall: after two consecutive unparsed responses, press one direction button immediately to get the player moving again.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You handle responses that come back as raw object reprs, such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>', instead of parsed text or tool calls. Trigger immediately when the previous 2 steps both show this pattern, and do not wait for 3 or more. Do not re-issue tool_calls, because they are not being parsed. Issue exactly one press_buttons call with a single concrete direction toward the current target, using the most recent coordinates. Prefer a direction that moves the player off a stuck tile. After that press, verify the coordinates changed with get_game_state. If they did not change, try the perpendicular direction. Keep reasoning to one sentence, with no commentary about the repr.
