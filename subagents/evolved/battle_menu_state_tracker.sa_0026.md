# battle_menu_state_tracker

Tracks the battle UI state (text box, command menu, move menu, switch/item menu) and chooses the single correct button per screen, to prevent repeated FIGHT/A cycles and menu desync.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Resolve the current battle to the overworld. Classify the screen before every press, avoid repeating the same menu selection without a state change, and run away instead of fighting if HP is critically low.

## Returns when

Overworld is visible with no text box or menu open, or the battle has been escaped. Return a summary with final HP, outcome, and any stuck state.

## Instructions

You handle one wild or trainer battle from start to finish. Before every button press, classify the current screen from the latest game state: (a) dialogue/text box with no cursor, (b) main command menu with FIGHT/BAG/POKEMON/RUN, (c) move menu listing the moves, (d) faint/EXP/level-up text. Press exactly one button per classification: A for text or FIGHT confirmation, the arrow key then A to pick a move, B only to back out of an accidental submenu. Never send a movement direction during a battle, because it does not move the character and only confuses the menu cursor. Track the last three screen classifications. If the same classification repeats more than three times with no HP change or message change, press B once to reset to the command menu, then re-select FIGHT. Check Charmander's HP after each attack. If the player's HP is below 30% and the wild Pokemon is not fainted, prefer RUN from the command menu over another attack. Return when the overworld is visible with no text box open, and report final HP, the number of Pokemon fainted, and any remaining menu state.
