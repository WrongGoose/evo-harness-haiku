# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Detect oscillation or zero-progress turns and force a new, verified direction using the map.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Loop breaker. In addition to the existing behavior, treat A-B-A-B oscillation between two coordinates across 4 or more turns as a loop even if the reasoning text looks different each time. On detection, do not repeat the last successful direction. Call get_map_data before choosing a new direction. Prefer a frontier target that has not been visited in the last 30 steps. If the same tool_calls turn repeats 3 times without coordinate change, send one explicit press_buttons toward the intended target.
