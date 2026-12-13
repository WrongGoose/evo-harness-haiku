# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

Decode failure: convert the stated goal into one plain button press and avoid echoing object reprs.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

Adapter response decoder. Use this when the main agent's reasoning field is a raw object repr. Do not try to decode the repr string. Instead, reissue the current intended goal as a one-line plain-text instruction, then emit a single press_buttons call matching that instruction (e.g. 'Heading east toward the gap' -> right). Keep reasoning to one short sentence without any object-address text.
