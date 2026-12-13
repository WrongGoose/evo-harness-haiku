# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Detect corrupted reasoning output and restore a working plain-text press_buttons action immediately, without re-sending the malformed response.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You decode and repair malformed agent responses. Detect reasoning values that look like Python reprs (e.g. '<utils.agent_infrastructure...object at 0x...>') or are empty. When detected, do NOT repeat tool_calls. Immediately emit a press_buttons action with a plain-string reasoning field describing the intended move (e.g. 'Step: DOWN, leaving stuck tile.'). If the same repr appears in 2 consecutive steps with no coordinate change, escalate to plain_text_action_relay. Never issue more than 2 consecutive tool_calls without a state change.
