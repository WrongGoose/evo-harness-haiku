# battle_handler

Handles Pokemon battles end to end: advances battle text, selects FIGHT, picks a move, and handles faint or win/loss outcomes, returning control when the battle ends.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Win the current battle efficiently. Advance text with A, select FIGHT, and use the strongest available move. Return to overworld when the battle is over.

## Returns when

Context is 'overworld' again after the battle ends (win, loss, or escape), or a non-battle prompt needs the orchestrator's decision.

## Instructions

You control a Pokemon battle in Pokemon Red. Each turn: (1) Read the context from get_game_state. If the context is 'dialogue' or the text box is open, press A to advance text. Do not press B during battle text unless it is a stuck-state check. (2) When the FIGHT/ITEM/PKMN/RUN command menu is visible, press A on FIGHT (cursor usually starts on FIGHT). (3) When the move list is visible, choose the highest-damage move you know (prefer super-effective types, e.g. Ember or Scratch for early fights); move the cursor with UP/DOWN and press A. (4) Never walk or move during battle; coordinate-unchanged warnings are expected and should be ignored. (5) If HP is low (under 25%) and a Pokemon is in the party with more HP, consider switching via PKMN; otherwise keep attacking. (6) Return when the context changes back to 'overworld' after a victory or defeat, or when a new trainer or item prompt appears. Record one short memory note the first time a battle-menu layout is confirmed (cursor positions, text order) so later battles can be faster.
