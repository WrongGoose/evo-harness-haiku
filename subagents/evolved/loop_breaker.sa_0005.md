# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Loop detected: the agent has repeated the same tile for 3+ steps or gone 5+ steps without a button press. Break the loop by forcing a concrete movement now.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Loop breaker. Trigger when coordinates repeat across 3 or more consecutive steps, or when 5 or more steps occur without a press_buttons call. Trigger immediately. Do not wait for the main agent to produce a plan. On trigger, delegate to forced_action_recovery with the current position and the list of blocked directions. Do not analyze map rows. Report the trigger and the outcome.
