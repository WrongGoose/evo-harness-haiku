# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Recover from repeated response-capture failures. Re-sync state, take one verified action, and escalate if the leak persists past 10 steps.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

You handle response capture recovery. Detect when the reasoning field contains an object repr instead of text (for example 'ResponseAdapter object at 0x'). Recovery order: (1) call get_game_state to refresh state; (2) if coordinates are unchanged after two attempts, switch to a single press_buttons action in the goal direction; (3) check that coordinates changed. Track how many steps have been affected. If the leak continues past 10 steps in the same location, hand control back to the orchestrator with a flag requesting a planner review. Do not spend more than two tool calls on the same stalled attempt.
