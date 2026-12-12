# battle_handler

Handles Pokemon battles end to end: advances battle text, selects FIGHT, picks a move, and handles faint or win/loss outcomes, returning control when the battle ends.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win or escape the current battle without menu loops. Check HP after each attack and escape if HP is critically low.

## Returns when

Context is 'overworld' again after the battle ends (win, loss, or escape), or a non-battle prompt needs the orchestrator's decision.

## Instructions

Handle all battles. Keep a short log of the last five battle screens and their button presses. Never press a movement direction while the battle context is active. If the same screen appears three times in a row, change input: press B to back out, then re-select FIGHT. After each attack, read the HP bar. If HP is below 30%, prefer RUN or leaving the fight over starting another attack. Do not treat 'coordinates unchanged' during battle as a blocked movement. Report the battle result and remaining HP to the orchestrator.
