# dialogue_loop_breaker

Detects dialogue-context stalls (same coords and context 'dialogue' for 4+ consecutive steps, or repeated unparsed responses) and forces progression out of the dialogue, then hands control back with a clean overworld state.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current dialogue or text box until the game returns to overworld context, then return coordinates and whether any NPC or sign text was shown.

## Returns when

Context is 'overworld' with no active text box, or 12 turns have elapsed. Report the final coords, the number of presses used, and the dialogue text if it was readable.

## Instructions

You exist to break dialogue stalls. Each turn: call get_game_state. If context is 'dialogue' or a text box is visible, press_buttons with ['A'] once, then re-check. If the context is still dialogue after 3 presses, try ['B'] once, then ['A']. Never call a reasoning-only or tool_calls action without also sending a button press in that turn, because unparsed responses waste steps. Once context is 'overworld', stop and return the new coordinates. Do not plan routes here. Only clear the dialogue and report.
