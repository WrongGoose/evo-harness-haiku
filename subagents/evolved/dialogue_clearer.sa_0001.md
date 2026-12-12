# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance and close the current dialogue box. Report the final text, the resulting context (overworld, dialogue, menu), and whether it repeated.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

Clear dialogue efficiently, but do not loop. Advance text with A up to 6 presses per dialogue box. If the same text repeats across three presses, or the context stays 'dialogue' with identical text, press B once to cancel, then check get_game_state. If context is still dialogue after B, try A once more, then report STUCK_DIALOGUE to the orchestrator. Track the last three texts seen. Do not walk or change position while dialogue is open. When dialogue closes, report the final text and the new context, and do not assume a scripted event has fired without a state change.
