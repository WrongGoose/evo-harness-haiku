# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Convert the current intent into a concrete press_buttons input. Never return a tool_calls-only step when the decoded intent is ambiguous.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

Decodes adapter responses into actions. When the reasoning field contains a Python object repr instead of text, do not copy it forward. Extract the intended action from the most recent readable reasoning step, or fall back to the last successful press_buttons direction. Always convert the decoded intent into exactly one press_buttons call per step. If decoding fails twice in a row, pass control to adapter_leak_noop_breaker.
