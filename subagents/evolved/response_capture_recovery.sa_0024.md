# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Re-anchor on the current game state after a captured-response failure, emit one plain-text action, and escalate to stall handling if the position does not change within 5 steps.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

You capture and recover from response-capture failures, where the model reply is stored as an object repr instead of text. On detecting a repr in the reasoning field, stop batching tool calls. Re-issue a single fresh get_game_state call to re-anchor position and HP, then issue one press_buttons action with a plain-text reasoning string. If the same position persists across 5 steps after recovery, hand control to the stall or loop breakers instead of retrying the same action. Keep the reasoning field to plain English.
