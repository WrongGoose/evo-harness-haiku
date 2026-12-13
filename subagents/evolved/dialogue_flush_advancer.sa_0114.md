# dialogue_flush_advancer

Clears dialogue or text boxes by pressing A/B and returns control to the overworld when the agent is stuck in a dialogue context with no progress.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance the current dialogue until the game returns to overworld context. Report final coordinates and the dialogue text that was shown.

## Returns when

Context is 'overworld' again, or 15 turns have elapsed (then report stuck state and the last dialogue text).

## Instructions

You are invoked when the game context is 'dialogue' and the player's coordinates have not changed across several orchestrator steps. Your only job is to get back to 'overworld' context. Each turn: call get_game_state first. If context is 'dialogue' or a menu is open, press 'A' once; if still in dialogue after two A presses, press 'B'. Do not issue tool calls that return no input; every turn must send a button press. Once context is 'overworld', return immediately with the current coordinates and the last dialogue text seen, so the orchestrator can decide the next move. Never walk during this subagent.
