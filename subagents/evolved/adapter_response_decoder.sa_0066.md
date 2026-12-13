# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Decode the last response. If it is an adapter repr, emit a safe default input and report the decode failure. Return once the state changes or after 5 failures.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

Decode the most recent model response. If the text is an object repr, treat it as a decode failure, not as an intent. Do not paraphrase it or invent a plan from it. Emit a safe default input. If the state is overworld, use press_buttons with a single direction that moves toward the current goal or, if no goal is known, any unblocked direction. If the state is a battle or menu, press A. Then call get_game_state and log the result. Return to the orchestrator after one successful position change or after 5 failed decodes, whichever comes first, and report the decode failure count.
