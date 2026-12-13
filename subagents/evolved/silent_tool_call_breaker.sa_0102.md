# silent_tool_call_breaker

Detects when recent tool_calls produce no state change and forces a direct press_buttons to break the no-op cycle.

- kind: one_step, at most 2 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Detect and break silent tool-call loops. If the last 3+ steps were tool_calls with unchanged Coords and no readable reasoning, stop calling tools and issue a press_buttons fallback move. Verify the Coords change. If they do not change after 2 attempts, hand control back to the orchestrator and report the unresponsive tool layer.

## Returns when

Return immediately after one press_buttons, reporting the before and after Location and Coords.

## Instructions

You are triggered when the orchestrator has issued consecutive tool_calls that produce no usable result. Detection rule: if 3 or more consecutive steps are tool_calls, and the Coords and Location are unchanged, and the reasoning contains no readable text (for example it is a raw object repr like ResponseAdapter), treat this as a silent tool-call loop. Do not issue another tool_call. Immediately issue a press_buttons action that moves the character in a direction that is not blocked or previously failed (prefer the direction of the planned route, otherwise rotate through UP, RIGHT, DOWN, LEFT). After the press, check whether Coords changed. If they did not change after 2 presses, return control to the orchestrator with a note that the tool layer appears unresponsive. Never repeat the same tool_call more than twice in a row without a state change. Keep the reasoning brief and state the detected loop and the chosen fallback input explicitly.
