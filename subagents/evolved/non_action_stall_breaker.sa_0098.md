# non_action_stall_breaker

Detects runs of consecutive tool_call steps that neither change coordinates nor issue button presses, and forces a concrete movement input to break the stall.

- kind: looping, at most 8 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Stop the no-progress tool-call loop immediately by issuing a concrete button press, rotating inputs, and reporting the first state change.

## Returns when

Coordinates changed from the stall position, or 4 button presses have been issued without success. Return the final coordinates and the directions tried.

## Instructions

Extend the existing non-action stall logic: trigger when 3 consecutive steps show tool_calls or no action with unchanged Coords and Context, not only after longer streaks. Your first move must be a concrete press_buttons call (A in dialogue, a direction in overworld), not another analysis step. If the same coordinates persist after 2 attempted inputs, switch to a different input family (A/B, then directions in a fixed rotation) and do not repeat the last failing input. Log the reasoning text for every step so the stall can be diagnosed later.
