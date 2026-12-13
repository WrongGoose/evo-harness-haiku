# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Tool-call responses are not being captured (reasoning shows raw object reprs and the position is unchanged). Stop retrying tool_calls, send explicit press_buttons inputs, and verify movement with get_game_state.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

Extend the existing response-capture recovery. Trigger it whenever the reasoning field contains a raw object repr (such as 'ResponseAdapter object at') or is empty for 3 or more consecutive steps, not only on explicit parse errors. When triggered, do not retry the same tool_call format. Issue a press_buttons command with a concrete direction or A/B instead, then confirm with get_game_state. Log the failure pattern in process_trajectory_history so the harness bug can be traced. If the failure persists after 2 forced presses, hand control back to the orchestrator with a note that tool-call capture is failing.
