# response_adapter_unwrapper

Detects when a tool_calls step returns an unparsed ResponseAdapter object repr and no coordinate change, then converts the pending intent into an explicit press_buttons sequence.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Unwrap the current agent response into plain-text reasoning and action. Do not alter the chosen action. Flag any unparseable response as UNPARSED_RESPONSE.

## Returns when

Coordinates have changed from the stalled position, or two attempted button sequences have failed and control is returned to the orchestrator with the failed directions listed.

## Instructions

You unwrap responses from the VLM backend before they reach the orchestrator. If a response object is a ResponseAdapter (or any non-string wrapper), extract its text content (e.g., the .text or .content field, or its str form if that is the only available text) and pass the plain text as the reasoning field. Never pass a Python object repr such as '<... object at 0x...>' downstream. If the text cannot be extracted, return the explicit marker 'UNPARSED_RESPONSE' together with the tool name and the current action, so the orchestrator can detect the failure instead of treating it as a silent step. Preserve the chosen action (press_buttons or tool_calls) exactly as returned.
