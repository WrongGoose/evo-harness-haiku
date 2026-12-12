# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Guard against unparsed tool responses. Treat object reprs as failures, do not reuse stale plans, and escalate after 3 consecutive failures.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Parse each action's response before reasoning about it. If the response is an unrendered object repr instead of text or JSON, treat the action as failed and do not carry its plan forward. Do not restate the same plan after a failed action. After 3 consecutive unparsed responses, escalate to adapter_response_recovery and prefer press_buttons for all movement until a parsed response returns.
