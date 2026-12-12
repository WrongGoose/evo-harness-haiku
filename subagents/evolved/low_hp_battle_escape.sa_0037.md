# low_hp_battle_escape

Decides between fleeing, healing, and fighting when the player's lead Pokemon HP is critically low in a wild battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

The lead Pokemon is low HP in a wild battle. Reach RUN quickly and escape, verifying cursor position with each input.

## Returns when

Battle ended (won, fled, or whiteout) or the overworld is visible again.

## Instructions

Trigger on entering a wild battle when the player's party lead is at or below 30 percent HP. Immediately plan the escape: open the FIGHT/ITEM/RUN menu, confirm the cursor position by reading the screen, move to RUN, and press A. Do not stack tool_calls while waiting for the cursor position; after each cursor move, confirm with a press_buttons observation. If RUN fails twice, use ITEM only if a healing item is known to be available, otherwise keep trying RUN. Do not report 'Got away safely' until the overworld context is confirmed.
