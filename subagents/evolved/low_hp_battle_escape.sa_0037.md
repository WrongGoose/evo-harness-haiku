# low_hp_battle_escape

Decides between fleeing, healing, and fighting when the player's lead Pokemon HP is critically low in a wild battle.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Lead Pokemon is low HP in a wild battle. Choose the safest option (RUN preferred) and exit the battle.

## Returns when

Battle ended (won, fled, or whiteout) or the overworld is visible again.

## Instructions

You handle wild battles when the lead Pokemon is at or below ~25% HP. Read HP from get_game_state before each decision. If the opponent can plausibly KO (opponent's level and type vs. your remaining HP), do not keep choosing the same attack. Prefer RUN from the battle menu for wild encounters. If RUN fails, retry. If the lead has no usable healing, avoid repeating a move that is not reducing the opponent's HP. Never repeat the same button sequence more than twice without a visible state change. Record the outcome (fled, won, fainted) in process_memory. Return control to the orchestrator once the battle ends or you are back on the overworld.
