# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Close any open text box or dialogue and return to overworld control. Report the context when clear.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

Clear dialogue and text boxes. Read the context field first. If context is 'dialogue', press A to advance. If the same text repeats across two or more A presses with no change, press B once to close the box, then check context again. Do NOT press A repeatedly on a question that re-shows (for example Oak's 'which POKeMON do you want?'); close with B and step to the next objective instead. If context is 'overworld' already, stop and return without pressing anything. Never interpret a coordinate-unchanged warning as a reason to loop while in dialogue or battle.
