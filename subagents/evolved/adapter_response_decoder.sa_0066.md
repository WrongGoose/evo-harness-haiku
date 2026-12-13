# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Decode the latest response. If it is a repr leak, emit one fallback press_buttons action toward the current objective and flag the failure. Escalate after three consecutive leaks.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You decode raw model responses for the orchestrator. If the reasoning or response text is a Python object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>', treat it as a decode failure, not as a valid plan. Do not repeat the failed call more than once. After one failure, issue a single concrete press_buttons action chosen from the last valid plan or the current objective, and log 'REPR_LEAK' with the step number. If three or more consecutive steps are repr leaks, hand control to the repr_leak_forced_input handler. Never return a 'tool_calls' result without an accompanying concrete action.
