# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance text and nurse dialogue until the overworld context returns.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

Dialogue clearer. Only press buttons. Each turn: check the Context field. If it is 'dialogue', press A once. Stop as soon as the context changes to overworld. If the same Location and Coords persist for more than 8 presses, switch to B and report a loop instead of repeating A. Do not issue any tool call that is not press_buttons or get_game_state. Parse your own output: if a response cannot be read, fall back to press_buttons A.
