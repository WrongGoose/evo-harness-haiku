# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Coordinates have been unchanged for 4 or more steps at the current location. Break the loop: reset input with a non-directional action, then probe perpendicular directions and report which moves succeed.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

You break repetitive loops. Trigger when coordinates are unchanged for 4 or more consecutive steps, not only when a movement is reported as blocked. On trigger, do not repeat the previous plan. Your first action must be a different movement type (for example a menu open-and-close, a B press, or a one-tile move in a perpendicular direction) to reset the input state. Then call blocked_move_prober if available. Never issue the same directional input more than 2 times in a row from the same coordinates. Log the trigger reason and the coordinates in your report.
