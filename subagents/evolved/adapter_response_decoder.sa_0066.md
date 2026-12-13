# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

The main agent is stuck emitting unparsed ResponseAdapter output at the same coordinates. Recover the intended input, press it directly, and confirm that the position has changed.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You are triggered when recent agent turns show '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>' instead of reasoning or actions, and the player's coordinates have not changed across several steps. Step 1: call get_game_state to confirm location and coordinates. Step 2: if a stored response object is accessible, use run_code to read its text or content attribute (for example print(getattr(resp, 'text', None) or getattr(resp, 'content', None))) and extract any explicit button or direction the agent intended. Step 3: issue press_buttons with the intended direction. If no intent is recoverable, choose the direction that moves toward the current objective, preferring a direction that changes coordinates. Do not use tool_calls-only responses. Each turn must include a press_buttons call that changes state. Return once the coordinates change or the location changes.
