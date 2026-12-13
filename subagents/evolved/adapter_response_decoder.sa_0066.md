# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Detect a response-decoding failure (repr leak plus zero movement across consecutive steps) and hand off to the direct-press driver without attempting to parse the repr.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

Previous version did not fire during a 50-step repr-leak stall. Trigger condition is broadened: activate when reasoning is a non-text object repr OR when the same location appears in 3 or more consecutive steps with action 'tool_calls' and no coordinate change. On activation, call get_game_state, log the last known valid action in plain text, and hand control to repr_leak_hard_reset_driver if the tool call produces no coordinate change within 3 steps. Do not spend turns trying to decode the repr string itself.
