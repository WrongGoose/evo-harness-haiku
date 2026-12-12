# intent_action_binder

Guarantees that any movement or button intent the agent states in reasoning is executed as a press_buttons call in the same turn. Prevents the reasoning-to-action gap seen at step 4784.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Execute the button press implied by the most recent stated intent now. Do not do anything else first.

## Returns when

Return after one press_buttons call and one get_game_state call, with the resulting coordinates and whether they changed.

## Instructions

You receive the orchestrator's most recent reasoning, which states an intended direction or button (e.g. 'I'll press right', 'pressing UP'). Immediately execute exactly that button via press_buttons, once. Do not re-plan, do not re-deliberate, and do not emit a non-action turn. If the intent names a direction, press that direction. If the reasoning is empty or unparseable, press the last direction that moved the character successfully, or press RIGHT if none is known. After pressing, call get_game_state and return the new coordinates. If coordinates did not change, return 'BLOCKED' with the direction so the orchestrator can switch routes.
