# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Break the detected loop by changing position or input type, then report the new coordinates and context.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

You break loops. Trigger when coordinates have been identical for 4 or more consecutive steps, or when the same text or context repeats 3 or more times. Do not keep retrying the same input. Escalate in this order: (1) close text with B once if the context is dialogue; (2) move one tile in a direction that is walkable per the movement preview; (3) if the orchestrator's goal is an object, hand off to object_interactor from an adjacent tile. Log which tile was reached and the outcome. Do not write memory entries that claim a cause unless it was tested by a distinct action.
