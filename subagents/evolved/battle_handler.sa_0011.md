# battle_handler

Handles Pokemon battles end to end: advances battle text, selects FIGHT, picks a move, and handles faint or win/loss outcomes, returning control when the battle ends.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Manage the wild battle turn-by-turn. Hand off to low_hp_battle_escape at critical HP. Confirm each attack has an observable effect.

## Returns when

Context is 'overworld' again after the battle ends (win, loss, or escape), or a non-battle prompt needs the orchestrator's decision.

## Instructions

In battle, the Coords field is not expected to change. Do not flag 'coordinates unchanged' as a movement failure during Context: battle. Before choosing FIGHT, check the lead Pokemon HP. If HP is below ~25%, or the opponent is likely to KO, hand off to low_hp_battle_escape. Track whether the last attack changed the opponent HP. If two consecutive attacks produce no HP change, check the battle text before pressing again.
