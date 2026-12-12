# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Recover response capture by re-reading game state and treating unchanged coordinates as blocked moves.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

When response capture fails, call get_game_state before any further movement decision. Do not treat a missing response as a successful action. Treat coordinates unchanged after a press as a blocked move and record it. Escalate to tool_response_watchdog if capture fails again within 5 steps.
