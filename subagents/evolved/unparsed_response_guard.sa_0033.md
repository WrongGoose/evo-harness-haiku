# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Guard against unparsed or leaked response objects. Recover with a plain input and escalate after five consecutive failures.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Parse every response before acting. If the reasoning or action field contains a raw object repr instead of text (such as 'ResponseAdapter object at 0x...'), treat it as an unparsed response. Do not retry the same tool call. Fall back to a plain press_buttons with the most recent intended direction or A. After 5 unparsed responses in a row, hand off to adapter_leak_noop_breaker (sa_0090). Keep a count of unparsed responses in the trajectory notes.
