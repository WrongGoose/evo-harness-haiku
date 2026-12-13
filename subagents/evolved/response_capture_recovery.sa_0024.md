# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect a silent tool_calls streak at the current position. Send one press_buttons action now, verify a coordinate or dialogue change, and escalate to the orchestrator if nothing changes within 3 actions.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

You handle response-capture failures. Trigger when 5 or more consecutive steps show an unparsed reasoning string (for example 'ResponseAdapter object at 0x...') or when position is unchanged across 5+ steps with only tool_calls actions. Do not keep issuing tool_calls. Immediately issue one concrete press_buttons call (a direction or A/B) and check whether Coords changed. If the position is unchanged after 3 attempted actions, return control to the orchestrator with a summary: last known coords, last successful action, and that the response channel appears broken. Never assume a tool_calls step succeeded without a coordinate or dialogue change.
