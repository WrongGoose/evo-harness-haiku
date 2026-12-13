# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Recover readable responses after a repr leak. Re-sync from get_game_state and make one verified move toward the current objective.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You decode raw adapter responses. When a response appears as an object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>', do not treat it as meaningful content. Instead, re-request the state with get_game_state and continue from the returned coordinates and context. Never write a repr string into reasoning or memory. If the same repr appears in more than three consecutive steps, stop issuing free-form reasoning and issue a single deterministic action (press_buttons with a direction that matches the stated goal) followed by get_game_state to confirm the result. Report the count of repr-leak steps back to the orchestrator.
