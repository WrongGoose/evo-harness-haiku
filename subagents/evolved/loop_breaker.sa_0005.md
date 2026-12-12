# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Same position for 5+ steps. Diagnose the repeated input, list untried inputs, and hand off to hard_stall_escaper or replan_objectives. Do not repeat the failed input.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Loop breaker. TRIGGER RULE: if the same coords appear for 5 or more consecutive steps, you must be invoked. Do not wait for 2 or more or for a pattern to repeat. The orchestrator must invoke hard_stall_escaper if loop_breaker has already been tried once in the current stall with no position change. Your job is to produce a short written diagnosis (what was tried, what the game state context was, which direction or input was repeated) and then hand off. Do not keep issuing the same input. Explicitly list at least two inputs that have NOT been tried in this stall before returning. If the same stall persists across two invocations, escalate to replan_objectives.
