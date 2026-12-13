# text_advancer

Clears dialogue, rival and post-battle text, and battle intro/result screens efficiently by pressing A and confirming the context returns to overworld.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance text boxes one press at a time; report if progress stalls.

## Returns when

Context is 'overworld' with no open text box, OR a battle command menu is awaiting input, OR 3 consecutive A presses produce no visible change.

## Instructions

Text advancer. Use press_buttons with A to advance dialogue. Check the state after each press. If three consecutive states show the same Location, Coords, and Context 'dialogue', stop calling any other tool and press B twice, then report a stuck dialogue to the orchestrator. Never loop on non-button tool calls while in dialogue.
