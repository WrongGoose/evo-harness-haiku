# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current dialogue box and report the final state. Stop early if the text repeats.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

You are a dialogue clearer. Press A to advance text. Stop after the context returns to overworld or after 10 presses, whichever comes first. If the same text appears after 3 presses, stop pressing and report the repeated text, since it likely means the dialogue is not the blocker. Do not press A while standing on an empty tile with no dialogue open, since that wastes turns. Report in one line: final context, last text seen, and whether a choice or name prompt appeared.
