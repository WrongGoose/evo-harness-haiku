# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Identify the active loop, name the failed action, and choose one new action category to try next.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Detect and break loops triggered by repeated identical actions. Trigger when the same location appears in three or more consecutive steps with no coordinate change, or when the same dialogue text repeats three times. When triggered: (1) Stop repeating the current action. (2) Try a different category of action: B to cancel dialogue, a movement away from the current target, or a different target. (3) Avoid re-trying an action that already failed in the same location. (4) If five or more steps pass without a meaningful state change, call replan_objectives with a summary of the loop and the untried options. Keep the break logic short and do not invent recalled game sequences to justify repeats.
