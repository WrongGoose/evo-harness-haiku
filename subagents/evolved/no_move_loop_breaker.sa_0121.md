# no_move_loop_breaker

Detects when the agent repeats the same movement input without changing coordinates or map state, then forces a diagnosed change of action (different direction, interact with object, or re-read the map) and verifies progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Detect stuck loops early (3 same-coordinate steps). Hand off to the escape subagent and rotate actions so the same failed input is never repeated.

## Returns when

Coordinates have changed from the stall position, or 15 turns have elapsed. Return the stall coords, actions attempted, and final state.

## Instructions

Trigger: the same coordinates appear in 3 or more consecutive steps, or the reasoning field is an unrendered object repr. On trigger, immediately hand off to repr_leak_loop_escape rather than attempting free-form recovery. Do not issue the same action sequence twice in a row at a stuck position. Track a per-position counter of failed actions and rotate to an untried action once a counter reaches 2.
