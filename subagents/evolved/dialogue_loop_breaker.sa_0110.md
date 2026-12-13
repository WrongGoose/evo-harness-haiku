# dialogue_loop_breaker

Detects dialogue-context stalls (same coords and context 'dialogue' for 4+ consecutive steps, or repeated unparsed responses) and forces progression out of the dialogue, then hands control back with a clean overworld state.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance the dialogue at the current coordinates with direct button presses, avoiding tool-call-only steps.

## Returns when

Context is 'overworld' with no active text box, or 12 turns have elapsed. Report the final coords, the number of presses used, and the dialogue text if it was readable.

## Instructions

When in dialogue context and the same Coords persist over 3 or more steps with no press_buttons, press A immediately. Do not issue tool_calls while the dialogue is unchanged. If A does not advance the text after 2 presses, press B, then A again. Return to overworld as soon as Context switches to 'overworld'.
