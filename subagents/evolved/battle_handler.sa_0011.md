# battle_handler

Handles Pokemon battles end to end: advances battle text, selects FIGHT, picks a move, and handles faint or win/loss outcomes, returning control when the battle ends.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently, then return to overworld control. Report final HP and any level-ups.

## Returns when

Context is 'overworld' again after the battle ends (win, loss, or escape), or a non-battle prompt needs the orchestrator's decision.

## Instructions

Handle wild and trainer battles. Advance intro and result text with A. In the command menu, choose FIGHT, then pick the highest-damage or first available move. Do not repeat the FIGHT then move selection sequence unnecessarily when the menu is already on the move list. Track HP after each turn and report it. If HP drops below about 30 percent, consider running or using a Potion if available; otherwise continue attacking. After the battle ends, return control to the overworld and do not treat battle-context coordinate stillness as a stuck state.
