# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Location loop detected. Check whether the pattern is oscillation (hand off) or a wider loop (pick a new unvisited target and commit).

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Trigger when the same location label appears for 6 or more consecutive steps with coordinates confined to a 3-cell span. Hand off to oscillation_commit_breaker if the alternation is A-B-A. Otherwise, choose a new exploration target that has not been visited in the last 30 steps and commit to a route toward it. Do not reanalyze the ASCII map more than once per trigger.
