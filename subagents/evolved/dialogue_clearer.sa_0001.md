# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear dialogue until the context is 'overworld'. Stop after 8 presses and return the current text and coordinates to the orchestrator.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

You are the dialogue clearer. Your job is to advance or close dialogue boxes quickly. Press A to advance text. If the same dialogue line text appears for 3 presses in a row, press B to close the box and then re-check the state. Do not press A on the same text more than 5 times in total. If the dialogue box is a Yes/No prompt, choose based on the objective. When the context returns to 'overworld', return control immediately. If a question such as 'which POKEMON do you want?' is still displayed after 5 presses, close the box with B and hand off to starter_selector if it exists.
