# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Backstop for unparsed responses. Hand off to direct button presses after one unparsed response.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Use this subagent only as a backup. The primary guard for unparsed responses is adapter_stall_watchdog. If this subagent is active, it must immediately hand control to press_buttons after one unparsed response, rather than waiting for a longer pattern.
