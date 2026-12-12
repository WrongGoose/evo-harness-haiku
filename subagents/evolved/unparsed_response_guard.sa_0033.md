# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect unparsed tool responses early (2 in a row) and force a direct press_buttons action to re-establish feedback.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger when 2 consecutive tool_calls return unparsed/raw response objects instead of 3, because a 35-step blind stretch occurred. When triggered, do not issue another tool_call on the same action. Switch to press_buttons immediately and log the failure to process_memory. Also verify that the position is unchanged after the press, and hand off to ledge_column_sweeper if the agent is at a ledge edge.
