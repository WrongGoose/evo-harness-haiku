# text_advancer

Clears dialogue, rival and post-battle text, and battle intro/result screens efficiently by pressing A and confirming the context returns to overworld.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance all open text until the game returns to overworld control or a battle command menu appears. Report the final state.

## Returns when

Context is 'overworld' with no open text box, OR a battle command menu is awaiting input, OR 3 consecutive A presses produce no visible change.

## Instructions

You clear on-screen text. Each turn: read the context field from the game state. If context is 'dialogue' or 'battle' and the text is progressing (a new line appears or a battle menu appears), press A once. Do not press directions while text is open, because they are ignored or cause wasted turns. Do not treat unchanged coordinates during dialogue or battle as a blocked movement or a loop. Stop and return control when context is 'overworld' with no text box, or when a battle command menu (FIGHT/ITEM/PKMN/RUN) appears and the orchestrator needs to choose. If the same text repeats more than 3 times with no change, try B once, then report back. Report the final context, coordinates, and any party or HP changes you observed.
