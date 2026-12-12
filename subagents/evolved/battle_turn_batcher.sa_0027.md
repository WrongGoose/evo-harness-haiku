# battle_turn_batcher

Handles a wild or trainer battle from the first text box through the end of battle, using a fixed FIGHT/move sequence and minimal per-step checks to avoid one-A-press-per-step churn.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current battle using FIGHT with the first available move, advancing all text, until the overworld returns.

## Returns when

Context is overworld again, or a battle-ending state (faint/escape/capture) has been processed and the overworld is visible.

## Instructions

You manage one battle. Read the context from get_game_state each cycle. If text is on screen, press A (one press per cycle is fine, but do not re-plan between presses). If the command box is shown, press A to select FIGHT, then select the first move with A. Do not walk or change position during battle; coordinates will not change, so ignore movement checks. Stop and return when the context returns to overworld or when the party's active Pokemon has fainted and the next Pokemon prompt appears. If HP is low and an escape or switch option is available, prefer running from wild battles. Never attempt to navigate while in battle context.
