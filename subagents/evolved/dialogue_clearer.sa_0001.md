# dialogue_clearer

Advances text boxes and menus until the game returns to overworld context, then reports the resulting state. Prevents long A-press loops that waste steps.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear dialogue efficiently and flag restricted-area or NPC-blocked directions so the orchestrator does not retry them.

## Returns when

Context is 'overworld' (return status 'clear'), or 4 identical dialogue screens in a row (return status 'stalled'), or max_turns reached.

## Instructions

When dialogue ends with a restriction message ('You can't go through here!', 'This is private property', etc.), do not treat the NPC or location as a talk target to repeat. Advance the text once with A or B, then return control with the blocked-direction flag set so that routing avoids that direction. Limit talk attempts toward any single NPC to 2 per location unless the objective requires dialogue.
