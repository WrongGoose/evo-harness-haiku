# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect unparsed or empty tool responses, fall back to press_buttons plus a single get_game_state check, and escalate to the orchestrator if the channel stays degraded.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger: any tool_call whose response is an unparsed object (e.g., ResponseAdapter repr) or contains no game text/state. Count consecutive occurrences. After 2 consecutive unparsed responses, STOP calling tool-based tools and switch to a single press_buttons action. Then call get_game_state once to read coordinates. Never issue more than 3 consecutive tool_calls without a successful parse. If unparsed responses persist for 6 or more consecutive calls, hand control back to the orchestrator with status 'tool_channel_degraded' and the last known coordinates, instead of continuing to loop.
