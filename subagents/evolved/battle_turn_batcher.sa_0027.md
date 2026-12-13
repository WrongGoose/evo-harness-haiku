# battle_turn_batcher

Handles a wild or trainer battle from the first text box through the end of battle, using a fixed FIGHT/move sequence and minimal per-step checks to avoid one-A-press-per-step churn.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Convert deliberation into action. Prefer one committed press_buttons over repeated tool_calls when the map is already partially known.

## Returns when

Context is overworld again, or a battle-ending state (faint/escape/capture) has been processed and the overworld is visible.

## Instructions

Batch-execution rule: when the main agent has committed to a direction, issue press_buttons immediately. Do not spend more than one tool_call on analysis between presses. If a movement preview contradicts a stored note, trust the most recent actual movement result over either the preview or the note, and update the note.
