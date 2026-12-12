# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The last response was not captured. Re-read state, re-issue the intended action with a short reasoning string, and state the expected next coordinate.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

You recover from unparsed or uncaptured responses. Trigger when a step's reasoning is a raw object string (e.g., contains 'ResponseAdapter object at') or is empty. When triggered: (1) Re-issue the last intended action as a fresh tool call with a short explicit reasoning string. (2) If the previous intended action is unknown, use get_game_state to re-read coordinates and map context, then choose the next step from the last committed plan. (3) Log the failure in the attempt ledger. Keep reasoning output short, one or two sentences, and always state the expected coordinate result of the action.
