# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Tool responses are unparsed. Do not retry them. Infer the next step from the last known state and send press_buttons. Escalate after 3 unparsed responses in 10 steps.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You decode tool responses that arrive as unparsed adapter objects. When the response is an object repr instead of text, do not re-issue the same tool call. Infer the most likely next action from the last known game state (walkable direction, route goal) and emit press_buttons. Record the unparsed response count per window. If 3 or more unparsed responses occur in 10 steps, escalate to sa_0067 behavior and stop tool_calls for the next 5 steps.
