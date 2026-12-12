# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect tool_call no-op loops (same coords for 3+ steps with tool_calls). Break them immediately with one physical press and report the outcome.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

Trigger when the same location and coordinates repeat for 3 or more consecutive steps where the action was tool_calls with no state change. The orchestrator must not call tool_calls a fourth time. Instead, call press_buttons with one direction. If the reasoning field shows an unrendered object, treat it as an empty response. Report the failure mode and the forced press result. Do not write long analysis before pressing.
