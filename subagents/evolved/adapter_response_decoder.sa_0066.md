# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Restore readable reasoning for every step. If decoding fails, immediately escalate to silent_tool_call_watchdog.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

Decode ResponseAdapter objects into the underlying text and action. If the decoded reasoning is missing or truncated, record 'DECODE_FAILED' in the trajectory notes and fall back to get_game_state plus press_buttons. Never leave a step without either a decoded action or an explicit recovery press. Flag any repeated ResponseAdapter output for the same coordinates as a stall signal.
